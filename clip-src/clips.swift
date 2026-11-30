import Foundation
import CoreGraphics
import ImageIO
let scene = CommandLine.arguments[1], outDir = CommandLine.arguments[2]
let base = "/Users/ugopossenti/Documents/Claude/portfolio-site/images/"
func load(_ p: String) -> CGImage { CGImageSourceCreateImageAtIndex(CGImageSourceCreateWithURL(URL(fileURLWithPath: base+p) as CFURL, nil)!, 0, nil)! }
let W = 1200, H = 750, FPS = 30
func ease(_ t: Double) -> Double { t < 0.5 ? 4*t*t*t : 1 - pow(-2*t+2, 3)/2 }
func rr(_ c: CGContext, _ r: CGRect, _ rad: CGFloat) { c.addPath(CGPath(roundedRect: r, cornerWidth: rad, cornerHeight: rad, transform: nil)) }
func gradient(_ c: CGContext, _ a: [CGFloat], _ b: [CGFloat]) {
  let g = CGGradient(colorSpace: CGColorSpaceCreateDeviceRGB(), colorComponents: a + b, locations: [0,1], count: 2)!
  c.drawLinearGradient(g, start: CGPoint(x:0,y:CGFloat(H)), end: CGPoint(x:CGFloat(W),y:0), options: [])
}
func save(_ c: CGContext, _ i: Int) {
  let url = URL(fileURLWithPath: String(format: "%@/f%04d.png", outDir, i))
  let d = CGImageDestinationCreateWithURL(url as CFURL, "public.png" as CFString, 1, nil)!
  CGImageDestinationAddImage(d, c.makeImage()!, nil); CGImageDestinationFinalize(d)
}
func newCtx() -> CGContext { let c = CGContext(data: nil, width: W, height: H, bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!; c.interpolationQuality = .high; return c }

if scene == "register" {
  let names = ["register/app-login.png","register/app-dashboard.png","register/app-class.png","register/app-grades.png","register/app-circulars.png"]
  let imgs = names.map(load)
  let step = 1.6, total = step * Double(imgs.count), n = Int(total * Double(FPS))
  let pw: CGFloat = 300, ph: CGFloat = 620, bez: CGFloat = 11
  for f in 0..<n {
    let c = newCtx()
    gradient(c, [0.04,0.38,0.45,1], [0.09,0.58,0.62,1])
    let t = Double(f) / Double(FPS)
    let prog = (floor(t/step) + ease((t/step).truncatingRemainder(dividingBy: 1))) // eased, cyclic
    // draw far to near so the center sits on top
    let order = (0..<imgs.count).sorted { abs(Double($0) - prog.truncatingRemainder(dividingBy: Double(imgs.count))) > abs(Double($1) - prog.truncatingRemainder(dividingBy: Double(imgs.count))) }
    let pr = prog.truncatingRemainder(dividingBy: Double(imgs.count))
    for i in order {
      var d = Double(i) - pr
      let n5 = Double(imgs.count)
      if d > n5/2 { d -= n5 }; if d < -n5/2 { d += n5 }
      let ad = min(abs(d), 1.6)
      let s = CGFloat(1 - 0.16 * min(ad,1))
      let alpha = CGFloat(max(0.0, 1 - 0.55 * min(ad,1)) * (abs(d) > 2.2 ? 0 : 1))
      if alpha <= 0.01 { continue }
      let cx = CGFloat(W)/2 + CGFloat(d) * 330, cy = CGFloat(H)/2
      c.saveGState(); c.setAlpha(alpha)
      c.translateBy(x: cx, y: cy); c.scaleBy(x: s, y: s)
      let body = CGRect(x: -pw/2, y: -ph/2, width: pw, height: ph)
      c.setShadow(offset: CGSize(width: 0, height: -14), blur: 34, color: CGColor(gray: 0, alpha: 0.35))
      c.setFillColor(CGColor(red: 0.06, green: 0.07, blue: 0.08, alpha: 1)); rr(c, body, 44); c.fillPath()
      c.setShadow(offset: .zero, blur: 0)
      let scr = body.insetBy(dx: bez, dy: bez)
      c.saveGState(); rr(c, scr, 34); c.clip()
      c.setFillColor(CGColor(gray: 1, alpha: 1)); c.fill(scr)
      let im = imgs[i]; let sc = scr.width / CGFloat(im.width); let ih = CGFloat(im.height) * sc
      c.draw(im, in: CGRect(x: scr.minX, y: scr.maxY - ih, width: scr.width, height: ih))
      c.restoreGState()
      c.setFillColor(CGColor(red: 0.06, green: 0.07, blue: 0.08, alpha: 1)); rr(c, CGRect(x: -38, y: ph/2 - bez - 22, width: 76, height: 22), 11); c.fillPath()
      c.restoreGState()
    }
    save(c, f)
  }
} else if scene == "dashboard" {
  let im = load("dashboard-inline1.png")
  let n = 8 * FPS
  let winW: CGFloat = 860, winX = (CGFloat(W) - winW)/2, top: CGFloat = 70, bar: CGFloat = 40
  let vh = CGFloat(H) - top - 36
  let ih = winW * CGFloat(im.height) / CGFloat(im.width)
  let range = ih - vh
  for f in 0..<n {
    let c = newCtx()
    gradient(c, [0.02,0.16,0.11,1], [0.05,0.32,0.20,1])
    let t = Double(f) / Double(FPS)
    var p: Double
    if t < 0.4 { p = 0 } else if t < 4.4 { p = ease((t-0.4)/4.0) } else if t < 4.9 { p = 1 } else if t < 7.7 { p = 1 - ease((t-4.9)/2.8) } else { p = 0 }
    let win = CGRect(x: winX, y: CGFloat(H) - top - vh - bar, width: winW, height: vh + bar)
    c.setShadow(offset: CGSize(width: 0, height: -16), blur: 40, color: CGColor(gray: 0, alpha: 0.4))
    c.setFillColor(CGColor(gray: 1, alpha: 1)); rr(c, win, 16); c.fillPath()
    c.setShadow(offset: .zero, blur: 0)
    c.saveGState(); rr(c, win, 16); c.clip()
    c.setFillColor(CGColor(gray: 0.94, alpha: 1)); c.fill(CGRect(x: win.minX, y: win.maxY - bar, width: winW, height: bar))
    for (k, col) in [(0, [1.0,0.37,0.34]), (1, [1.0,0.74,0.18]), (2, [0.16,0.8,0.25])].enumerated().map({ ($0.offset, $0.element.1) }) {
      c.setFillColor(CGColor(red: col[0], green: col[1], blue: col[2], alpha: 1)); c.fillEllipse(in: CGRect(x: win.minX + 16 + CGFloat(k)*20, y: win.maxY - bar/2 - 6, width: 12, height: 12))
    }
    c.setFillColor(CGColor(gray: 1, alpha: 1)); rr(c, CGRect(x: win.minX + 120, y: win.maxY - bar + 8, width: winW - 240, height: 24), 12); c.fillPath()
    let viewport = CGRect(x: win.minX, y: win.minY, width: winW, height: vh)
    c.saveGState(); c.clip(to: viewport)
    let off = CGFloat(p) * range
    c.draw(im, in: CGRect(x: win.minX, y: viewport.maxY - ih + off, width: winW, height: ih))
    c.restoreGState(); c.restoreGState()
    save(c, f)
  }
}
