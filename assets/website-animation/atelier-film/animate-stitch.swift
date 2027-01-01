import Foundation
import CoreGraphics
import ImageIO
import CoreImage
import UniformTypeIdentifiers

let arguments = CommandLine.arguments
let sourceURL = URL(fileURLWithPath: arguments[1])
guard let source = CGImageSourceCreateWithURL(sourceURL as CFURL, nil),
      let photograph = CGImageSourceCreateImageAtIndex(source,0,nil) else { fatalError("Cannot open photograph") }
let w = photograph.width, h = photograph.height
let W = CGFloat(w), H = CGFloat(h)
let rgb = CGColorSpace(name: CGColorSpace.sRGB)!
let ci = CIContext(options: [.cacheIntermediates: false])
let rowBytes = w * 4
let frames = 120

func path(_ points: [(CGFloat,CGFloat)]) -> CGPath {
    let p = CGMutablePath()
    if let first = points.first { p.move(to: CGPoint(x:first.0,y:first.1)) }
    for a in points.dropFirst() { p.addLine(to: CGPoint(x:a.0,y:a.1)) }
    p.closeSubpath()
    return p
}
func makeMask(_ p: CGPath, softness: CGFloat) -> CGImage {
    let maskContext = CGContext(data:nil,width:w,height:h,bitsPerComponent:8,bytesPerRow:w,space:CGColorSpaceCreateDeviceGray(),bitmapInfo:CGImageAlphaInfo.none.rawValue)!
    maskContext.setFillColor(gray:0,alpha:1); maskContext.fill(CGRect(x:0,y:0,width:w,height:h))
    maskContext.translateBy(x:0,y:H); maskContext.scaleBy(x:1,y:-1)
    maskContext.setFillColor(gray:1,alpha:1); maskContext.addPath(p); maskContext.fillPath()
    let gray = maskContext.makeImage()!
    if softness <= 0 {return gray}
    let ptr = maskContext.data!.assumingMemoryBound(to: UInt8.self)
    var pixels = Array(UnsafeBufferPointer(start:ptr,count:w*h)).map { Float($0) }
    let rad = max(1,Int(softness*0.80))
    var temp = pixels
    let denom = Float(rad*2+1)
    for _ in 0..<3 {
        for y in 0..<h {
            let base=y*w
            var v:Float=0
            for x in -rad...rad {v += pixels[base+min(w-1,max(0,x))]}
            for x in 0..<w {
                temp[base+x] = v/denom
                v += pixels[base+min(w-1,x+rad+1)] - pixels[base+max(0,x-rad)]
            }
        }
        for x in 0..<w {
            var v:Float=0
            for y in -rad...rad {v += temp[min(h-1,max(0,y))*w+x]}
            for y in 0..<h {
                pixels[y*w+x] = v/denom
                v += temp[min(h-1,y+rad+1)*w+x] - temp[max(0,y-rad)*w+x]
            }
        }
    }
    let data = Data(pixels.map {UInt8(max(0,min(255,$0)))})
    return CGImage(width:w,height:h,bitsPerComponent:8,bitsPerPixel:8,bytesPerRow:w,space:CGColorSpaceCreateDeviceGray(),bitmapInfo:CGBitmapInfo(rawValue:0),provider:CGDataProvider(data:data as CFData)!,decode:nil,shouldInterpolate:true,intent:.defaultIntent) ?? gray
}
func topDraw(_ c: CGContext, _ img: CGImage, dx: CGFloat = 0, dy: CGFloat = 0){
    c.saveGState()
    c.translateBy(x:dx,y:H+dy); c.scaleBy(x:1,y:-1)
    c.draw(img,in:CGRect(x:0,y:0,width:W,height:H))
    c.restoreGState()
}
// Soft masks select the real photographic background and the needle assembly.
// The upper housing and stationary presser foot remain untouched.
let fabricMask = makeMask(path([(38,375),(220,365),(300,362),(345,382),(409,383),(476,362),(536,331),(577,303),(625,270),(710,235),(775,218),(775,438),(38,438)]), softness:20)
let oldThreadMask = makeMask(path([(361,0),(372,0),(387,66),(399,134),(416,212),(433,290),(442,319),(427,320),(420,290),(404,212),(388,134),(375,66)]),softness:2.0)
let oldNeedleMask = makeMask(path([(430,72),(463,72),(462,110),(455,181),(451,250),(445,330),(438,333),(431,230),(429,132)]),softness:1.6)
let oldNeedleTipMask = makeMask(path([(435,287),(450,287),(448,330),(443,334),(437,334),(435,320)]),softness:1.4)
let needleShape = path([(431,69),(461,71),(459,108),(453,180),(450,240),(445,307),(443,332),(440,327),(436,238),(433,170),(432,109)])
// Masks use Quartz bitmap coordinates; reconstruct a top-oriented clipping rect before image draw.
func masked(_ c:CGContext,_ mask:CGImage,_ dx:CGFloat,_ dy:CGFloat) {
    c.saveGState()
    // CGImage mask is produced top-down. Flip only for clip installation.
    c.translateBy(x:0,y:H); c.scaleBy(x:1,y:-1)
    c.clip(to:CGRect(x:0,y:0,width:W,height:H),mask:mask)
    c.scaleBy(x:1,y:-1); c.translateBy(x:0,y:-H)
    topDraw(c,photograph,dx:dx,dy:dy)
    c.restoreGState()
}
func drawFrame(_ index:Int) -> CGContext {
    let c = CGContext(data:nil,width:w,height:h,bitsPerComponent:8,bytesPerRow:rowBytes,space:rgb,bitmapInfo:CGBitmapInfo.byteOrder32Little.rawValue | CGImageAlphaInfo.premultipliedFirst.rawValue)!
    c.interpolationQuality = .high
    c.translateBy(x:0,y:H); c.scaleBy(x:1,y:-1)
    topDraw(c,photograph)
    let t = Double(index)/30.0
    let turns = t*3.25
    let phase = turns-floor(turns)
    // Needle rises sharply, returns steadily, and fabric advances only while it is clear of the material.
    let rise = CGFloat((0.5-0.5*cos(2*Double.pi*phase))*32.0)
    let advanceWindow = min(1.0,max(0.0,(phase-0.27)/0.37))
    let feed = CGFloat((floor(turns)+advanceWindow)*0.92)
    masked(c,fabricMask,-feed,feed*0.64)
    masked(c,oldThreadMask,12,0)
    masked(c,oldNeedleTipMask,15,0)
    // Needle cutout retains the original photographed steel texture.
    c.saveGState()
    c.clip(to:CGRect(x:421,y:75,width:51,height:258))
    c.translateBy(x:0,y:-rise)
    c.addPath(needleShape); c.clip()
    topDraw(c,photograph)
    c.restoreGState()
    // Upper thread from guide to needle eye. A subtle slack curve follows the cycle.
    let end = CGPoint(x:441.0,y:325.0-rise)
    let slack = CGFloat(sin(Double.pi*phase))*3
    let thread = CGMutablePath()
    thread.move(to:CGPoint(x:366,y:-4))
    thread.addCurve(to:end,control1:CGPoint(x:387+slack,y:110),control2:CGPoint(x:415-slack,y:230-rise*0.5))
    c.setLineCap(.round)
    c.setStrokeColor(red:0.23,green:0.12,blue:0.067,alpha:0.85); c.setLineWidth(1.50)
    c.addPath(thread); c.strokePath()
    // A second finer fiber highlight gives the thread a tactile, not painted, appearance.
    c.setStrokeColor(red:0.68,green:0.46,blue:0.28,alpha:0.34);c.setLineWidth(0.45)
    c.addPath(thread);c.strokePath()
    // Add newly formed seam segments only as the fabric is fed.
    let completed = Int(floor(turns))
    for j in 0..<completed {
        let n = CGFloat(j+1)
        let x = 420 - n*1.7, y = 343+n*1.09
        if x < 401 || y > 368 { continue }
        c.setLineCap(.round)
        c.setStrokeColor(red:0.25,green:0.15,blue:0.09,alpha:0.53)
        c.setLineWidth(1.05)
        c.move(to:CGPoint(x:x,y:y));c.addLine(to:CGPoint(x:x-1.1,y:y+0.72));c.strokePath()
    }
    return c
}
if arguments.count > 2 && arguments[2] == "--preview" {
    for i in [0,4,7,15,50,95] {
        let cg = drawFrame(i).makeImage()!
        let url=URL(fileURLWithPath:".render/stitch-preview-\(i).png")
        let dest=CGImageDestinationCreateWithURL(url as CFURL,UTType.png.identifier as CFString,1,nil)!
        CGImageDestinationAddImage(dest,cg,nil);CGImageDestinationFinalize(dest)
    }
} else {
    for index in 0..<frames {
        let c = drawFrame(index)
        let size = rowBytes*h
        FileHandle.standardOutput.write(Data(bytes:c.data!,count:size))
    }
}
