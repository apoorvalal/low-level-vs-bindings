// Weighted least squares with optional additive fixed effects.
// Usage: ./bench-cpp input.csv REPS
#include <armadillo>
#include <ensmallen.hpp>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using Clock = std::chrono::steady_clock;
using Vec = std::vector<double>;
using std::size_t;
using std::runtime_error;

double elapsed_ms(Clock::time_point start) {
    return std::chrono::duration<double, std::milli>(Clock::now() - start).count();
}

struct Table {
    std::vector<Vec> cols;  // y, w, f0, ..., x0, ...
    size_t nf;
};

Table load(const char* path) {
    std::ifstream in(path);
    std::string line, name;
    if (!std::getline(in, line)) throw runtime_error("cannot read header");
    std::istringstream header(line);
    std::vector<std::string> names;
    while (std::getline(header, name, ',')) {
        if (!name.empty() && name.back() == '\r') name.pop_back();
        if (name.size() >= 2 && name.front() == '"' && name.back() == '"')
            name = name.substr(1, name.size() - 2);
        names.push_back(name);
    }
    const size_t k = names.size();
    if (k < 3 || names[0] != "y" || names[1] != "w")
        throw runtime_error("expected y,w,[f0,...,]x0,...");
    size_t nf = 0;
    while (2 + nf < k && names[2 + nf] == "f" + std::to_string(nf)) ++nf;
    if (k == 2 + nf) throw runtime_error("missing x0");
    for (size_t i = 2 + nf; i < k; ++i)
        if (names[i] != "x" + std::to_string(i - 2 - nf))
            throw runtime_error("unexpected column: " + names[i]);

    Table t{std::vector<Vec>(k), nf};
    size_t row = 1;
    while (std::getline(in, line)) {
        ++row;
        if (!line.empty() && line.back() == '\r') line.pop_back();
        const char* p = line.c_str();
        for (size_t j = 0; j < k; ++j) {
            char* end;
            double z = std::strtod(p, &end);
            if (p == end || !std::isfinite(z) || *end != (j + 1 == k ? '\0' : ','))
                throw runtime_error("bad numeric field or width at line " + std::to_string(row));
            if (j == 1 && z <= 0) throw runtime_error("weights must be positive");
            if (j >= 2 && j < 2 + nf && (z != std::trunc(z) || std::abs(z) >= 0x1p53))
                throw runtime_error("FE IDs must be exactly represented integers");
            t.cols[j].push_back(z);
            p = end + 1;
        }
    }
    if (in.bad() || t.cols[0].empty()) throw runtime_error("empty or unreadable table");
    return t;
}

// One projection block. Compute group indices and masses once per fit.
struct Groups {
    std::vector<size_t> ids;
    Vec mass, means;
    Groups(const Vec& labels, const arma::vec& w) {
        std::unordered_map<long long, size_t> code;
        ids.reserve(labels.size());
        for (size_t i = 0; i < labels.size(); ++i) {
            const auto key = static_cast<long long>(labels[i]);
            auto entry = code.emplace(key, code.size());
            if (entry.second) mass.push_back(0.);
            size_t id = entry.first->second;
            ids.push_back(id);
            mass[id] += w[i];
        }
        means.resize(mass.size());
    }

    double project(arma::mat& z, const arma::vec& w) {
        double change = 0.;
        for (size_t j = 0; j < z.n_cols; ++j) {
            double* column = z.colptr(j);
            std::fill(means.begin(), means.end(), 0.);
            for (size_t i = 0; i < ids.size(); ++i) means[ids[i]] += w[i] * column[i];
            for (size_t g = 0; g < mass.size(); ++g) {
                means[g] /= mass[g];
                change = std::max(change, std::abs(means[g]));
            }
            for (size_t i = 0; i < ids.size(); ++i) column[i] -= means[ids[i]];
        }
        return change;
    }
};

void absorb(arma::mat& z, const arma::vec& w, const Table& t) {
    if (!t.nf) return;
    std::vector<Groups> blocks;
    blocks.reserve(t.nf);
    for (size_t j = 0; j < t.nf; ++j) blocks.emplace_back(t.cols[2+j], w);
    for (int sweep = 0; sweep < 10000; ++sweep) {
        double largest = 0.;
        for (auto& block : blocks) largest = std::max(largest, block.project(z, w));
        if (t.nf == 1 || largest <= 1e-12) return;
    }
    throw runtime_error("absorption did not converge after 10000 sweeps");
}

// The parameter is theta = R b for the scaled, weighted design X = Q R.
// L-BFGS minimizes the actual residual loss; QR only changes coordinates.
struct LeastSquares {
    const arma::mat& Q;
    const arma::vec& y;

    double EvaluateWithGradient(const arma::mat& theta, arma::mat& gradient) const {
        arma::vec residual = Q * theta - y;
        gradient = Q.t() * residual;
        return 0.5 * arma::dot(residual, residual);
    }
};

double fit(const Table& t) {
    const size_t n = t.cols[0].size(), p = t.cols.size() - 2 - t.nf;
    if (p > n) throw runtime_error("fewer observations than regressors");
    arma::vec w(t.cols[1]);
    w /= arma::mean(w);
    if (!w.is_finite() || w.min() <= 0) throw runtime_error("invalid normalized weights");
    const arma::vec sqrtw = arma::sqrt(w);
    const double root_n = std::sqrt(double(n));
    arma::mat z(n, p + 1, arma::fill::none);
    arma::vec scale(p + 1);
    // Initial weighted RMS normalization keeps FE tolerance scale independent.
    for (size_t j = 0; j <= p; ++j) {
        const auto& v = t.cols[j ? j + 1 + t.nf : 0];
        std::copy(v.begin(), v.end(), z.colptr(j));
        scale[j] = arma::norm(z.col(j) % sqrtw) / root_n;
        if (scale[j] == 0 && j == 0) scale[j] = 1.;
        if (!(scale[j] > 0) || !std::isfinite(scale[j])) throw runtime_error("singular scale");
        z.col(j) /= scale[j];
    }
    absorb(z, w, t);
    z.each_col() %= sqrtw;
    for (size_t j = 0; j <= p; ++j) {
        const double rms = arma::norm(z.col(j)) / root_n;
        if (rms <= 1e-12 && j == 0) continue;
        if (!(rms > 1e-12)) throw runtime_error("regressor absorbed by FE");
        z.col(j) /= rms;
        scale[j] *= rms;
    }

    arma::mat Q, R;
    if (!arma::qr_econ(Q, R, z.cols(1,p))) throw runtime_error("QR decomposition failed");
    if (arma::abs(R.diag()).min() <= 1e-12 * root_n)
        throw runtime_error("rank-deficient design");
    const arma::vec y = z.col(0);
    LeastSquares objective{Q, y};
    arma::mat theta(p, 1, arma::fill::zeros), gradient;
    ens::L_BFGS optimizer(10, 1000, 1e-4, .9, 1e-13, 0.);
    optimizer.Optimize(objective, theta);
    const double loss = objective.EvaluateWithGradient(theta, gradient);
    if (!std::isfinite(loss) || !gradient.is_finite() || arma::norm(gradient, "fro") > 1e-10*root_n)
        throw runtime_error("L-BFGS failed projected gradient check");
    // Convert optimizer coordinates back to original units.
    arma::vec b;
    if (!arma::solve(b, arma::trimatu(R), theta, arma::solve_opts::no_approx))
        throw runtime_error("ill-conditioned coordinate transform");
    const double beta = b[0] * scale[0] / scale[1];
    if (!std::isfinite(beta)) throw runtime_error("nonfinite coefficient");
    return beta;
}

int main(int argc, char** argv) try {
    if (argc != 3) throw runtime_error("usage: bench-cpp CSV_PATH REPS");
    char* end;
    const long reps = std::strtol(argv[2], &end, 10);
    if (*end || reps <= 0) throw runtime_error("REPS must be a positive integer");
    auto start = Clock::now();
    const auto table = load(argv[1]);
    const double read_ms = elapsed_ms(start);
    const double warmup = fit(table);
    Vec times;
    double beta = warmup;
    for (long r = 0; r < reps; ++r) {
        start = Clock::now();
        beta = fit(table);
        times.push_back(elapsed_ms(start));
        if (std::abs(beta - warmup) > 1e-11 * (1 + std::abs(warmup)))
            throw runtime_error("inconsistent replications");
    }
    std::cout << std::setprecision(17) << "{\"beta\":" << beta
              << ",\"read_ms\":" << read_ms << ",\"fit_ms\":[";
    for (size_t i = 0; i < times.size(); ++i) std::cout << (i ? "," : "") << times[i];
    std::cout << "]}\n";
    return 0;
} catch (const std::exception& error) {
    std::cerr << "bench-cpp: " << error.what() << '\n';
    return 1;
}
