#!/bin/bash
# Test script for SunnyGo iOS app project structure
# This validates the basic structure since the app contains no testable logic

set -e

echo "Testing SunnyGo project structure..."

# Test 1: Check that required files exist
echo "Test 1: Checking required files exist..."
if [ ! -f "SunnyGo/ViewController.swift" ]; then
    echo "FAIL: ViewController.swift should exist"
    exit 1
fi
if [ ! -f "SunnyGoTests/SunnyGoTests.swift" ]; then
    echo "FAIL: Test file should exist"
    exit 1
fi
if [ ! -f "SunnyGo/AppDelegate.swift" ]; then
    echo "FAIL: AppDelegate.swift should exist"
    exit 1
fi
if [ ! -f "SunnyGo/SceneDelegate.swift" ]; then
    echo "FAIL: SceneDelegate.swift should exist"
    exit 1
fi
if [ ! -f "SunnyGoUITests/SunnyGoUITests.swift" ]; then
    echo "FAIL: UI test file should exist"
    exit 1
fi
echo "PASS: All required files exist"

# Test 2: Check that view controller has expected content
echo "Test 2: Checking ViewController.swift content..."
if ! grep -q "class ViewController" SunnyGo/ViewController.swift; then
    echo "FAIL: ViewController class should be defined"
    exit 1
fi
if ! grep -q "UIViewController" SunnyGo/ViewController.swift; then
    echo "FAIL: ViewController should inherit from UIViewController"
    exit 1
fi
echo "PASS: ViewController has expected content"

# Test 3: Check that unit test file exists and has expected content
echo "Test 3: Checking SunnyGoTests.swift content..."
if ! grep -q "class SunnyGoTests" SunnyGoTests/SunnyGoTests.swift; then
    echo "FAIL: SunnyGoTests class should be defined"
    exit 1
fi
if ! grep -q "XCTestCase" SunnyGoTests/SunnyGoTests.swift; then
    echo "FAIL: SunnyGoTests should inherit from XCTestCase"
    exit 1
fi
echo "PASS: SunnyGoTests has expected content"

# Test 4: Check that UI test file exists and has expected content
echo "Test 4: Checking SunnyGoUITests.swift content..."
if ! grep -q "class SunnyGoUITests" SunnyGoUITests/SunnyGoUITests.swift; then
    echo "FAIL: SunnyGoUITests class should be defined"
    exit 1
fi
if ! grep -q "XCTestCase" SunnyGoUITests/SunnyGoUITests.swift; then
    echo "FAIL: SunnyGoUITests should inherit from XCTestCase"
    exit 1
fi
echo "PASS: SunnyGoUITests has expected content"

echo ""
echo "All tests passed!"
