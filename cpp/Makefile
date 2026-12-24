PREFIX ?= /opt/homebrew
CXXFLAGS ?= -O3 -DNDEBUG -std=c++17 -Wall -Wextra
PYTHON ?= python3

bench-cpp: bench.cpp
	$(CXX) $(CPPFLAGS) -I$(PREFIX)/include $(CXXFLAGS) $< $(LDFLAGS) -L$(PREFIX)/lib -larmadillo -o $@

.PHONY: check
check: bench-cpp
	$(PYTHON) check.py
