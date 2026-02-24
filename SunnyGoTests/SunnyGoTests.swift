//
//  SunnyGoTests.swift
//  SunnyGoTests
//
//  Created by nickyslicks on 2/22/17.
//  Copyright © 2017 nickyslicks. All rights reserved.
//

import XCTest
@testable import SunnyGo

class SunnyGoTests: XCTestCase {
    
    override func setUp() {
        super.setUp()
        // Put setup code here. This method is called before the invocation of each test method in the class.
    }
    
    override func tearDown() {
        // Put teardown code here. This method is called after the invocation of each test method in the class.
        super.tearDown()
    }
    
    func testHexStringToUIColorValid() {
        // Test valid hex color conversion
        let vc = ViewController()
        let color = vc.hexStringToUIColor(hex: "#FF5733")
        XCTAssertNotEqual(color, UIColor.gray, "Should not return gray for valid hex")
    }
    
    func testHexStringToUIColorInvalidLength() {
        // Test invalid hex color (wrong length)
        let vc = ViewController()
        let color = vc.hexStringToUIColor(hex: "#ABC")
        XCTAssertEqual(color, UIColor.gray, "Should return gray for invalid hex length")
    }
    
    func testHexStringToUIColorNoPrefix() {
        // Test hex color without # prefix
        let vc = ViewController()
        let color = vc.hexStringToUIColor(hex: "FF5733")
        XCTAssertNotEqual(color, UIColor.gray, "Should handle hex without # prefix")
    }
    
    func testHexStringToUIColorWhitespace() {
        // Test hex color with whitespace
        let vc = ViewController()
        let color = vc.hexStringToUIColor(hex: "  #FF5733  ")
        XCTAssertNotEqual(color, UIColor.gray, "Should handle hex with whitespace")
    }
    
    func testPerformanceExample() {
        // This is an example of a performance test case.
        self.measure {
            // Put the code you want to measure the time of here.
        }
    }
    
}
