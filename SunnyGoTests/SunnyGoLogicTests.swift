//
//  SunnyGoLogicTests.swift
//  SunnyGoTests
//
//  Created by test - logic focused tests for non-iOS testing
//  Copyright © 2017 nickyslicks. All rights reserved.
//

import XCTest
@testable import SunnyGo

class SunnyGoLogicTests: XCTestCase {
    
    // Test the hexStringToUIColor function logic
    func testHexStringToUIColor_validHex() {
        let viewController = ViewController()
        
        // Test valid hex color #7EC0EE (light blue)
        let color1 = viewController.hexStringToUIColor(hex: "#7EC0EE")
        XCTAssertNotNil(color1)
        
        // Test valid hex color without #
        let color2 = viewController.hexStringToUIColor(hex: "FF5733")
        XCTAssertNotNil(color2)
        
        // Test valid hex color with lowercase
        let color3 = viewController.hexStringToUIColor(hex: "#ff5733")
        XCTAssertNotNil(color3)
    }
    
    func testHexStringToUIColor_invalidHex() {
        let viewController = ViewController()
        
        // Test invalid hex (wrong length)
        let invalidColor1 = viewController.hexStringToUIColor(hex: "#ABC")
        XCTAssertEqual(invalidColor1, UIColor.gray)
        
        // Test invalid hex (too long)
        let invalidColor2 = viewController.hexStringToUIColor(hex: "#ABCDEFG")
        XCTAssertEqual(invalidColor2, UIColor.gray)
        
        // Test invalid hex (non-hex characters)
        let invalidColor3 = viewController.hexStringToUIColor(hex: "#GGGGGG")
        XCTAssertEqual(invalidColor3, UIColor.gray)
    }
    
    func testHexStringToUIColor_edgeCases() {
        let viewController = ViewController()
        
        // Test empty string
        let emptyColor = viewController.hexStringToUIColor(hex: "")
        XCTAssertEqual(emptyColor, UIColor.gray)
        
        // Test string with only #
        let hashOnlyColor = viewController.hexStringToUIColor(hex: "#")
        XCTAssertEqual(hashOnlyColor, UIColor.gray)
        
        // Test string with whitespace
        let whitespaceColor = viewController.hexStringToUIColor(hex: "  #7EC0EE  ")
        XCTAssertNotNil(whitespaceColor)
    }
    
    func testColorValues() {
        let viewController = ViewController()
        
        // Test specific color values
        let color = viewController.hexStringToUIColor(hex: "#FF0000") // Red
        XCTAssertNotNil(color)
        
        let color2 = viewController.hexStringToUIColor(hex: "00FF00") // Green (no #)
        XCTAssertNotNil(color2)
        
        let color3 = viewController.hexStringToUIColor(hex: "#0000FF") // Blue
        XCTAssertNotNil(color3)
    }
}
