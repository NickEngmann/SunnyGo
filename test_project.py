# Test file for SunnyGo iOS app
# This tests the basic project structure since the app contains no testable logic

import os
import pytest


def test_project_structure():
    """Test that the project has the expected structure"""
    # Check that required files exist
    assert os.path.exists('SunnyGo/ViewController.swift'), "ViewController.swift should exist"
    assert os.path.exists('SunnyGoTests/SunnyGoTests.swift'), "Test file should exist"
    assert os.path.exists('SunnyGo/AppDelegate.swift'), "AppDelegate.swift should exist"
    assert os.path.exists('SunnyGo/SceneDelegate.swift'), "SceneDelegate.swift should exist"


def test_view_controller_exists():
    """Test that the view controller file exists and has expected content"""
    with open('SunnyGo/ViewController.swift', 'r') as f:
        content = f.read()
    
    assert 'ViewController' in content, "ViewController class should be defined"
    assert 'UIViewController' in content, "ViewController should inherit from UIViewController"


def test_test_file_exists():
    """Test that the test file exists"""
    with open('SunnyGoTests/SunnyGoTests.swift', 'r') as f:
        content = f.read()
    
    assert 'SunnyGoTests' in content, "Test class should be defined"
    assert 'XCTestCase' in content, "Test class should inherit from XCTestCase"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
