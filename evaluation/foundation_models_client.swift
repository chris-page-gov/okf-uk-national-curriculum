// Local, text-only adapter for macOS Foundation Models.
import Foundation
import FoundationModels

let prompt = String(data: FileHandle.standardInput.readDataToEndOfFile(), encoding: .utf8) ?? ""
let model = SystemLanguageModel.default
let availability = String(describing: model.availability)
let receipt = "@@CLIENT_METADATA@@provider=Apple Foundation Models; system_model=SystemLanguageModel.default; availability=\(availability); os=\(ProcessInfo.processInfo.operatingSystemVersionString)\n"
FileHandle.standardOutput.write(Data(receipt.utf8))
guard availability == "available" else {
    fputs("The local system model is unavailable: \(availability)\n", stderr)
    exit(2)
}
let session = LanguageModelSession()
do {
    let response = try await session.respond(to: prompt)
    print(response.content)
} catch {
    fputs("Foundation Models generation failed: \(error)\n", stderr)
    exit(3)
}
