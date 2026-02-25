#!/usr/bin/env python3
"""
Tests for SunnyGo iOS project structure.
Since this is an iOS Swift app, full UI testing requires macOS/Xcode.
This test verifies project structure and file integrity in Docker.
"""

import os
import unittest


class TestSunnyGoProject(unittest.TestCase):
    """Test project structure and file integrity."""
    
    def test_project_directory_exists(self):
        """Test that the project directory exists."""
        project_dir = os.path.dirname(os.path.abspath(__file__))
        self.assertTrue(os.path.isdir(project_dir))
    
    def test_main_swift_file_exists(self):
        """Test that the main Swift source file exists."""
        main_swift = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ViewController.swift')
        self.assertTrue(os.path.isfile(main_swift))
    
    def test_app_delegate_file_exists(self):
        """Test that the AppDelegate.swift file exists."""
        app_delegate = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'AppDelegate.swift')
        self.assertTrue(os.path.isfile(app_delegate))
    
    def test_main_storyboard_exists(self):
        """Test that the Main.storyboard file exists."""
        storyboard = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Main.storyboard')
        self.assertTrue(os.path.isfile(storyboard))
    
    def test_info_plist_exists(self):
        """Test that the Info.plist file exists."""
        info_plist = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Info.plist')
        self.assertTrue(os.path.isfile(info_plist))
    
    def test_project_file_exists(self):
        """Test that the .xcodeproj directory exists."""
        xcodeproj = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'SunnyGo.xcodeproj')
        self.assertTrue(os.path.isdir(xcodeproj))
    
    def test_view_controller_has_expected_class(self):
        """Test that ViewController.swift contains expected class definition."""
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ViewController.swift'), 'r') as f:
            content = f.read()
        self.assertIn('class ViewController: UIViewController', content)
    
    def test_app_delegate_has_expected_class(self):
        """Test that AppDelegate.swift contains expected class definition."""
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'AppDelegate.swift'), 'r') as f:
            content = f.read()
        self.assertIn('class AppDelegate: UIResponder, UIApplicationDelegate', content)
    
    def test_project_has_readme(self):
        """Test that the project has a README file."""
        readme = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'README.md')
        self.assertTrue(os.path.isfile(readme))
    
    def test_swift_files_have_content(self):
        """Test that Swift source files have non-zero content."""
        swift_files = ['ViewController.swift', 'AppDelegate.swift']
        for file in swift_files:
            filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), file)
            with open(filepath, 'r') as f:
                content = f.read()
            self.assertGreater(len(content), 0, f"{file} should have content")


if __name__ == '__main__':
    unittest.main()
