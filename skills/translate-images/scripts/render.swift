import AppKit
let args = CommandLine.arguments
precondition(args.count == 4, "Expected source directory, translation JSON and destination directory")
let rows = try JSONDecoder().decode([[String]].self, from:Data(contentsOf:URL(fileURLWithPath:args[2])))
let dest = URL(fileURLWithPath:args[3])
let fm = FileManager.default
try fm.createDirectory(at:dest,withIntermediateDirectories:true)
let cream = NSColor(srgbRed:250/255,green:247/255,blue:242/255,alpha:1)
let teal = NSColor(srgbRed:58/255,green:95/255,blue:106/255,alpha:1)
func fill(_ color:NSColor,_ y:Int,_ h:Int){
 color.setFill()
 NSRect(x:0,y:y,width:1080,height:h).fill()
}
func block(_ text:String,_ face:String,_ size:Int,_ x:Int,_ y:Int,_ w:Int,_ h:Int,_ color:NSColor = .black){
 for n in stride(from:size,through:32,by:-1) {
  let font=NSFont(name:face,size:CGFloat(n))!
  let attr:[NSAttributedString.Key:Any]=[.font:font,.foregroundColor:color]
  func width(_ s:String)->CGFloat { (s as NSString).size(withAttributes:attr).width }
  var lines=[String]()
  for para in text.components(separatedBy:"\n"){
   var line=""
   for word in para.components(separatedBy:" ") {
    let candidate=line.isEmpty ? word : line+" "+word
    if width(candidate)>CGFloat(w) && !line.isEmpty { lines.append(line);line=word }
    else {line=candidate}
   }
   lines.append(line)
  }
  let step=Int(Double(n)*1.28)
  if lines.count*step>h || lines.contains(where:{width($0)>CGFloat(w)}) { continue }
  for (j,line) in lines.enumerated(){
   (line as NSString).draw(at:NSPoint(x:x,y:y+j*step),withAttributes:attr)
  }
  print(n,lines.count,terminator:" ")
  return
 }
 fatalError("Overflow: "+text)
}
for (i,row) in rows.enumerated(){
 let name=String(format:"%02d.png",i+1)
 let path=dest.appendingPathComponent(name)
 let src=URL(fileURLWithPath:args[1]).appendingPathComponent(name)
 precondition(!fm.fileExists(atPath:path.path) && row.count>=2)
 let img=NSImage(contentsOf:src)!
 let bmp=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:1080,pixelsHigh:1350,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
 precondition(img.representations.first!.pixelsWide==1080 && img.representations.first!.pixelsHigh==1350)
 NSGraphicsContext.saveGraphicsState()
 NSGraphicsContext.current=NSGraphicsContext(bitmapImageRep:bmp)
 let t=NSAffineTransform()
 t.translateX(by:0,yBy:1350);t.scaleX(by:1,yBy:-1);t.concat()
 let ctx=NSGraphicsContext.current!.cgContext
 NSGraphicsContext.current=NSGraphicsContext(cgContext:ctx,flipped:true)
 img.draw(in:NSRect(x:0,y:0,width:1080,height:1350),from:.zero,operation:.copy,fraction:1,respectFlipped:true,hints:nil)
 print(name,terminator:" ")
 if i==0 {
  fill(teal,515,340)
  block(row[0],"AvenirNext-Bold",103,66,550,958,270,cream)
 } else {
  fill(cream,745,605)
  block("\(i). "+row[0],"Georgia",74,88,785,925,100)
  block(row[1],"AvenirNext-Medium",43,90,908,912,424)
  if row.count>2 {
   fill(teal,0,738)
   block(row[2],"Georgia",70,83,100,930,330,NSColor(srgbRed:0.66,green:0.77,blue:0.8,alpha:1))
   block(row[0],"Georgia",78,83,480,930,108,cream)
  }
 }
 NSGraphicsContext.restoreGraphicsState()
 try bmp.representation(using:.png,properties:[:])!.write(to:path,options:.withoutOverwriting)
 print()
}
