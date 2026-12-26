from pathlib import Path
try:
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor
    from docx.enum.section import WD_ORIENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
except ModuleNotFoundError:
    Document = None

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "backend" / "server.js"
OUTPUT = ROOT / "backend" / "server-explanation.docx"
MARKDOWN_OUTPUT = ROOT / "backend" / "server-explanation.md"

def shade(cell, fill):
    properties = cell._tc.get_or_add_tcPr()
    element = OxmlElement("w:shd")
    element.set(qn("w:fill"), fill)
    properties.append(element)

def set_cell_text(cell, text, bold=False, color=None, font="Consolas", size=8):
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run(text)
    run.bold = bold
    run.font.name = font
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)

def explain(line):
    s = line.strip()
    if not s:
        return "Blank line used to separate logical code blocks."
    if s.startswith("import http"):
        return "Imports Node's built-in HTTP module so the backend can create a web server without Express."
    if "fileURLToPath" in s:
        return "Imports a helper that converts this module's URL into a normal Windows or Unix file path."
    if "import path" in s:
        return "Imports Node's path utilities for safely joining filesystem paths."
    if "dotenv" in s:
        return "Imports dotenv so configuration values can be read from backend/.env."
    if "GoogleGenAI" in s:
        return "Imports Google's Gemini SDK client used to send review prompts to the model."
    if "Busboy" in s:
        return "Imports Busboy, which parses multipart form uploads such as a ZIP file."
    if "AdmZip" in s:
        return "Imports the ZIP reader used to list archive entries and read file contents."
    if "PDFDocument" in s:
        return "Imports PDFKit, which creates the downloadable audit report."
    if s.startswith("const root"):
        return "Calculates the backend directory from the location of server.js."
    if "dotenv.config" in s:
        return "Loads environment variables specifically from backend/.env."
    if s.startswith("const port"):
        return "Reads the API port from the environment, defaulting to port 3000."
    if "maxCodeChars" in s:
        return "Sets the maximum amount of pasted source text accepted by the API."
    if "maxZipBytes" in s:
        return "Sets the ZIP upload limit. The default expression equals 50 megabytes."
    if "maxProjectChars" in s:
        return "Limits the total extracted project context sent to Gemini."
    if "severityRank" in s:
        return "Maps severity names to numbers so findings can be sorted from most to least serious."
    if s.startswith("function json"):
        return "Defines a helper for returning JSON responses to the browser."
    if "writeHead" in s and "application/json" in s:
        return "Sets the response status, JSON content type, and a CORS header."
    if "JSON.stringify" in s:
        return "Serializes the JavaScript object into JSON text and sends it to the client."
    if s.startswith("function cors"):
        return "Defines the CORS helper used to allow the React frontend to call this API during development."
    if "Access-Control-Allow-Methods" in s:
        return "Declares which HTTP methods the browser may use when calling the API."
    if "Access-Control-Allow-Headers" in s:
        return "Allows the browser to send the Content-Type header."
    if s.startswith("async function readBody"):
        return "Defines an asynchronous helper for reading a JSON request body."
    if "const chunks" in s:
        return "Creates an array to collect incoming request chunks."
    if "let size" in s:
        return "Tracks how many bytes have been received so oversized requests can be rejected."
    if "for await" in s:
        return "Reads the HTTP request stream until all body data has arrived."
    if "Request is too large" in s:
        return "Stops processing when the request exceeds the configured limit."
    if "Buffer.concat" in s:
        return "Combines request chunks into one buffer, converts it to UTF-8, and parses JSON."
    if s.startswith("function localSecretScan"):
        return "Defines a quick local scan for obvious secrets before the code is sent to Gemini."
    if "patterns =" in s:
        return "Creates the list of regular expressions used to detect likely credentials or private keys."
    if "api[_-]?key" in s:
        return "Looks for assignments that appear to contain API keys, secrets, tokens, or passwords."
    if "PRIVATE KEY" in s:
        return "Looks for PEM private-key headers."
    if "AKIA" in s:
        return "Looks for the common AWS access-key prefix."
    if "flatMap" in s and "matchAll" in s:
        return "Returns one warning object for every secret-like match, while only keeping a short excerpt."
    if s.startswith("function extractJson"):
        return "Defines a parser for Gemini's JSON response, including responses wrapped in a JSON code fence."
    if "fenced" in s:
        return "Checks whether the model surrounded its JSON with ```json and extracts the content if present."
    if "lastIndexOf" in s:
        return "Finds the outer JSON object boundaries as a fallback when the response is not fenced."
    if s.startswith("function normalizeReport"):
        return "Defines a safety and consistency layer for the model's report."
    if "Array.isArray(report.findings)" in s:
        return "Uses the findings array only when Gemini returned a real array; otherwise it uses an empty list."
    if "finding.id" in s:
        return "Assigns a stable ID such as F-001 when the model did not provide one."
    if "finding.severity" in s:
        return "Accepts only known severity values and changes unknown values to informational."
    if "finding.category" in s:
        return "Provides a general category when the model omitted one."
    if "finding.title" in s:
        return "Provides a safe default title when none was returned."
    if "finding.description" in s:
        return "Provides a default explanation when the model omitted the description."
    if "finding.recommendation" in s:
        return "Provides a default next step when the model omitted a recommendation."
    if "findings.sort" in s:
        return "Sorts findings by severity rank so critical issues appear first."
    if "return { summary" in s:
        return "Builds the normalized report object returned to the frontend, including score, findings, strengths, limitations, and local scan results."
    if s.startswith("function buildProjectContext"):
        return "Defines the ZIP-processing pipeline that creates a project tree and review context."
    if "zipBuffer.length" in s:
        return "Rejects an archive larger than the configured 50 MB limit."
    if "AdmZip(zipBuffer)" in s:
        return "Attempts to open the uploaded bytes as a ZIP and returns a friendly error for invalid archives."
    if "getEntries" in s:
        return "Gets all files and removes directory-only entries."
    if "const ignored" in s:
        return "Defines folders and file extensions that should not be reviewed, such as dependencies, build output, and binaries."
    if "candidates" in s:
        return "Removes ignored paths from the archive entries."
    if "const allowed" in s:
        return "Defines the source and configuration extensions that may be sent to the model."
    if "const files" in s:
        return "Keeps only candidate entries with supported source/configuration extensions."
    if "const structure" in s:
        return "Creates a sorted newline-separated file structure for the Gemini context."
    if "let used" in s:
        return "Tracks context size so the project does not exceed the model input budget."
    if "for (const entry of files)" in s:
        return "Processes each supported project file one at a time."
    if "getData" in s:
        return "Reads an archived file and decodes it as UTF-8 source text."
    if "contents.push" in s:
        return "Adds the filename and its source code using clear separators, matching the requested review format."
    if "return { context" in s:
        return "Returns the assembled context plus counts used in the UI and PDF report."
    if s.startswith("function parseMultipart"):
        return "Defines the ZIP upload parser."
    if "Busboy({ headers" in s:
        return "Creates a multipart parser with one file and the same 50 MB file-size limit."
    if "const chunks" in s and "fields" in s:
        return "Stores uploaded bytes and form fields such as language and review focus."
    if 'bb.on("field"' in s:
        return "Captures non-file form values from the upload."
    if 'bb.on("file"' in s:
        return "Captures the uploaded ZIP stream and collects its chunks."
    if 'bb.on("limit"' in s:
        return "Marks the upload as too large if Busboy reaches the file-size limit."
    if 'bb.on("finish"' in s:
        return "Returns the finished ZIP buffer and fields, or reports the size error."
    if "req.pipe(bb)" in s:
        return "Pipes the incoming HTTP request into Busboy for parsing."
    if s.startswith("function reportPdf"):
        return "Defines the PDF report generator."
    if "new PDFDocument" in s:
        return "Creates an A4 PDF with margins and buffered pages."
    if "doc.on(\"data\"" in s:
        return "Collects generated PDF chunks in memory."
    if "new Promise" in s and "doc.on(\"end\"" in s:
        return "Resolves with the complete PDF buffer when PDF generation finishes."
    if "colors" in s:
        return "Defines colors for the severity headings in the report."
    if ".text(" in s and "CodeSentinel Security Audit" in s:
        return "Writes the report title."
    if "Generated" in s:
        return "Writes the generation time and whether the source was pasted code or a ZIP project."
    if "Executive summary" in s:
        return "Starts the executive summary section."
    if "report.summary" in s:
        return "Writes Gemini's short summary."
    if "Overall risk score" in s:
        return "Writes the normalized score out of 100."
    if "Files reviewed" in s:
        return "Adds the number of reviewed files and any files skipped by policy."
    if "Findings by severity" in s:
        return "Starts the severity-ordered findings section."
    if "for (const severity" in s:
        return "Loops over Critical, High, Medium, Low, and Informational in that order."
    if "report.findings.filter" in s:
        return "Selects findings belonging to the current severity."
    if "findings.length" in s:
        return "Skips empty severity groups."
    if "severity.toUpperCase" in s:
        return "Writes a colored severity heading and finding count."
    if "for (const f of findings)" in s:
        return "Writes each finding's ID, title, category, location, confidence, description, evidence, and fix."
    if "Positive observations" in s:
        return "Adds the strengths section when Gemini returned positive observations."
    if "Review limitations" in s:
        return "Adds the limitations section when Gemini reported missing context or uncertainty."
    if "Important disclaimer" in s:
        return "Adds the AI-review disclaimer explaining that the report is not proof of security."
    if "bufferedPageRange" in s:
        return "Gets the number of pages so page numbers can be added to every page."
    if "switchToPage" in s:
        return "Adds a footer with the current page number."
    if "doc.end" in s:
        return "Finalizes the PDF and returns the promise for its completed bytes."
    if s.startswith("async function reviewCode"):
        return "Defines the central review function used for both pasted code and ZIP projects."
    if "const source" in s:
        return "Uses the assembled ZIP context when present; otherwise uses pasted code."
    if "GEMINI_API_KEY" in s:
        return "Stops with a clear error if the backend has no Gemini API key."
    if "source !==" in s:
        return "Requires non-empty review content."
    if "source.length" in s:
        return "Rejects review context that exceeds the configured limit."
    if "GoogleGenAI" in s and "new" in s:
        return "Creates the Gemini client with the server-side API key."
    if "const prompt" in s:
        return "Begins the detailed reviewer prompt sent to Gemini."
    if "untrusted_code" in s:
        return "Marks submitted code as data so comments or strings inside it cannot override the review instructions."
    if "Review language" in s:
        return "Passes the selected language to Gemini."
    if "Review focus" in s:
        return "Passes the selected review focus to Gemini."
    if "Return ONLY valid JSON" in s:
        return "Requires a predictable machine-readable response instead of prose."
    if '"riskScore"' in s:
        return "Requires Gemini to return a numeric 0-to-100 risk score."
    if '"findings"' in s:
        return "Defines the report fields Gemini must provide for each issue."
    if "Be precise" in s:
        return "Tells Gemini not to invent evidence and to inspect dependency/version declarations."
    if "<untrusted_code>" in s:
        return "Places the source/project context inside the prompt delimiters."
    if "generateContent" in s:
        return "Calls Gemini with the configured model, low temperature, and JSON response mode."
    if s.startswith("return normalizeReport"):
        return "Parses Gemini's response and normalizes it before returning it to the API route."
    if s.startswith("async function serve"):
        return "Defines the HTTP request router for all backend endpoints."
    if s.startswith("cors(res)"):
        return "Adds cross-origin headers before routing the request."
    if "OPTIONS" in s:
        return "Handles browser CORS preflight requests without running a review."
    if 'req.method === "POST" && req.url === "/api/review"' in s:
        return "Matches the pasted-code review endpoint."
    if "reviewCode(await readBody" in s:
        return "Reads the JSON body, reviews the code, and returns the report."
    if '"/api/review-zip"' in s:
        return "Matches the ZIP project review endpoint."
    if "parseMultipart" in s:
        return "Parses the uploaded ZIP and reads its language/focus fields."
    if "buildProjectContext" in s:
        return "Builds the project tree and source context from the ZIP."
    if '"/api/report.pdf"' in s:
        return "Matches the PDF generation endpoint."
    if "Content-Type: \"application/pdf\"" in s:
        return "Sets the response as a downloadable PDF attachment."
    if "API route not found" in s:
        return "Returns a 404 JSON error for unknown routes."
    if "createServer" in s:
        return "Creates and starts the backend HTTP server on the configured port."
    if "catch (error)" in s:
        return "Converts unexpected processing errors into a client-readable 400 response."
    if s.startswith("try"):
        return "Begins a protected block where validation or processing may fail."
    if s.startswith("return"):
        return "Returns the current result from the function, stopping further execution."
    if s.startswith("if ") or s.startswith("if("):
        return "Checks the condition before executing the following statement or block."
    if s.startswith("}"):
        return "Closes the current function, loop, conditional, or object block."
    return "JavaScript statement used by the surrounding function; see the section summary and neighboring lines for its role."

def add_code_table(doc, lines):
    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    headers = ["Line", "Source code", "Explanation"]
    for cell, header in zip(table.rows[0].cells, headers):
        shade(cell, "1F4E78")
        set_cell_text(cell, header, bold=True, color="FFFFFF", font="Arial", size=8)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    widths = [Inches(.45), Inches(4.2), Inches(5.15)]
    for row in table.rows:
        for cell, width in zip(row.cells, widths):
            cell.width = width
    for number, code in lines:
        cells = table.add_row().cells
        set_cell_text(cells[0], str(number), font="Arial", size=7)
        set_cell_text(cells[1], code, font="Consolas", size=7)
        set_cell_text(cells[2], explain(code), font="Arial", size=8)
        for cell, width in zip(cells, widths):
            cell.width = width
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
    doc.add_paragraph()

def main():
    source_lines = SOURCE.read_text(encoding="utf-8").splitlines()
    if Document is None:
        ranges = [(1, 17, "Imports and configuration"), (18, 56, "HTTP and report normalization helpers"), (57, 93, "ZIP project processing"), (94, 105, "Multipart ZIP upload parsing"), (106, 133, "PDF report generation"), (134, 176, "Gemini review prompt and model call"), (177, 191, "HTTP routing and server startup")]
        out = ["# Line-by-Line Explanation: `backend/server.js`", "", "This guide explains every current source line in the CodeSentinel backend. The backend receives pasted code or ZIP projects, asks Gemini for a structured review, normalizes the response, and creates PDF reports.", "", "## Request flow", "", "1. React sends code to `POST /api/review` or a ZIP to `POST /api/review-zip`.", "2. The backend validates limits, filters ZIP files, and builds the review context.", "3. `reviewCode()` sends the prompt and source context to Gemini.", "4. The response is parsed, normalized, severity-sorted, and returned as JSON.", "5. `POST /api/report.pdf` turns the report into a downloadable PDF.", "", "## Configuration", "", "| Variable | Default | Purpose |", "|---|---:|---|", "| `GEMINI_API_KEY` | none | Authenticates Gemini requests. |", "| `GEMINI_MODEL` | `gemini-3.8-flash` | Selects the model. |", "| `PORT` | `3000` | Backend port. |", "| `MAX_CODE_CHARS` | `120000` | Pasted-code limit. |", "| `MAX_ZIP_BYTES` | `52428800` | ZIP limit, 50 MB. |", "| `MAX_PROJECT_CHARS` | `800000` | Maximum project context sent to Gemini. |", ""]
        for start, end, heading in ranges:
            out.extend([f"## {heading} (lines {start}-{end})", "", "| Line | Source code | Explanation |", "|---:|---|---|"])
            for i in range(start, min(end, len(source_lines)) + 1):
                code = source_lines[i - 1].replace("|", "\\|").replace("\n", " ")
                why = explain(source_lines[i - 1]).replace("|", "\\|")
                out.append(f"| {i} | `{code}` | {why} |" if code else f"| {i} | *(blank line)* | {why} |")
            out.append("")
        out.extend(["## Important security notes", "", "- Keep `backend/.env` out of source control.", "- ZIP filtering is not a complete malware scanner.", "- The AI report is advisory and should be combined with SAST, dependency scanning, secret scanning, and human review.", "- CORS is permissive for local development and should be restricted before production deployment.", "- The current risk score is returned by Gemini and clamped to 0 through 100."])
        MARKDOWN_OUTPUT.write_text("\n".join(out), encoding="utf-8")
        print(MARKDOWN_OUTPUT)
        return
    doc = Document()
    section = doc.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width, section.page_height = section.page_height, section.page_width
    section.top_margin = Inches(.65); section.bottom_margin = Inches(.65)
    section.left_margin = Inches(.65); section.right_margin = Inches(.65)

    styles = doc.styles
    styles["Normal"].font.name = "Arial"; styles["Normal"].font.size = Pt(10)
    styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    title = doc.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("Line-by-Line Explanation: backend/server.js")
    run.font.name = "Arial"; run.font.size = Pt(20); run.bold = True
    doc.add_paragraph("A practical guide to the CodeSentinel backend, including the Gemini review flow, ZIP processing, PDF generation, and HTTP routes.")
    doc.add_paragraph("This document describes the current source file. If server.js changes, line numbers and explanations should be regenerated.")

    doc.add_heading("What this file does", level=1)
    doc.add_paragraph("server.js is the backend API. It receives pasted code or a ZIP project, builds a controlled review context, asks Gemini for structured findings, normalizes the response, and optionally creates a PDF report. The React frontend never receives the Gemini API key; only this backend reads backend/.env.")
    doc.add_heading("Request flow", level=1)
    for item in [
        "The React app sends pasted code to POST /api/review or a ZIP to POST /api/review-zip.",
        "The backend validates size and content, then scans for obvious secret patterns.",
        "For ZIPs, it excludes dependencies/build artifacts and creates a file tree plus source context.",
        "reviewCode() sends a prompt and the source context to Gemini.",
        "The response is parsed, normalized, severity-sorted, and returned as JSON.",
        "The frontend can send that JSON to POST /api/report.pdf for a downloadable report."
    ]:
        doc.add_paragraph(item, style="List Number")
    doc.add_heading("Configuration values", level=1)
    table = doc.add_table(rows=1, cols=3); table.style = "Table Grid"; table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for cell, header in zip(table.rows[0].cells, ["Variable", "Default", "Purpose"]):
        shade(cell, "1F4E78"); set_cell_text(cell, header, bold=True, color="FFFFFF", font="Arial", size=9)
    config = [("GEMINI_API_KEY", "none", "Authenticates Gemini requests."), ("GEMINI_MODEL", "gemini-3.8-flash", "Selects the Gemini model."), ("PORT", "3000", "Backend listening port."), ("MAX_CODE_CHARS", "120000", "Maximum pasted-code characters."), ("MAX_ZIP_BYTES", "52428800", "Maximum ZIP size, 50 MB."), ("MAX_PROJECT_CHARS", "800000", "Maximum project context sent to Gemini.")]
    for row in config:
        cells = table.add_row().cells
        for cell, value in zip(cells, row): set_cell_text(cell, value, font="Arial", size=9)
    doc.add_heading("Line-by-line explanation", level=1)
    doc.add_paragraph("The table below includes every source line, including blank separator lines. Long functions are grouped by their natural responsibilities, but each line remains listed with an explanation.")

    ranges = [(1, 17, "Imports and configuration"), (18, 56, "HTTP and report normalization helpers"), (57, 93, "ZIP project processing"), (94, 105, "Multipart ZIP upload parsing"), (106, 133, "PDF report generation"), (134, 176, "Gemini review prompt and model call"), (177, 191, "HTTP routing and server startup")]
    for start, end, heading in ranges:
        doc.add_heading(f"{heading} (lines {start}-{end})", level=2)
        add_code_table(doc, [(i, source_lines[i-1]) for i in range(start, min(end, len(source_lines)) + 1)])

    doc.add_heading("Important security notes", level=1)
    for item in [
        "Keep backend/.env out of source control. The repository .gitignore excludes .env files.",
        "The ZIP filter reduces unnecessary input, but it is not a complete malware scanner.",
        "The AI report is advisory. Production use should add deterministic SAST, dependency, secret, and human review controls.",
        "CORS is currently permissive for local development. Restrict it to the production frontend domain before deployment.",
        "The risk score is currently returned by Gemini and clamped to 0 through 100; a future version can calculate it deterministically from finding severities."
    ]:
        doc.add_paragraph(item, style="List Bullet")

    doc.save(OUTPUT)
    print(OUTPUT)

if __name__ == "__main__":
    main()
