import Foundation
import Vision
for path in CommandLine.arguments.dropFirst() {
 let request = VNRecognizeTextRequest()
 request.recognitionLanguages = ["en-US", "fr-FR"]
 try VNImageRequestHandler(url:URL(fileURLWithPath:path)).perform([request])
 print(URL(fileURLWithPath:path).lastPathComponent)
 for o in request.results ?? [] {
  if let t=o.topCandidates(1).first {print(t.string)}
 }
}
