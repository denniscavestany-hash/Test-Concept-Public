#!/usr/bin/env bash

# Test script - Run test suite

set -e

echo "Running tests..."

# Run unit tests
# Run Python unit tests
echo "Running unit tests..."
if [ -d tests ] && [ -n "$(find tests -name 'test_*.py' 2>/dev/null)" ]; then
    python3 -m unittest discover -s tests -p 'test_*.py' -v
fi

# Run integration tests
# TODO: Add integration test command
echo "Running integration tests..."

# Generate coverage report
# TODO: Add coverage command
echo "Generating coverage report..."

echo "Tests complete!"
