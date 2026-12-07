<p align="center"><img src="assets/banner.svg" alt="CVForge" width="560"></p>

<h1 align="center">CVForge</h1>

<p align="center"><b>A free CV builder that checks your CV the way an applicant tracking system reads it, before you send it.</b></p>

<p align="center">
  <a href="https://josam999.github.io/cvforge/"><b>Open the app</b></a> ·
  <a href="#how-the-ats-score-works">How the score works</a> ·
  <a href="#limitations">Limitations</a>
</p>

<p align="center"><sub>عربي: صانع سيرة ذاتية مجاني يشتغل في المتصفح، بواجهة عربية وإنجليزية، مع فحص ATS ومطابقة إعلان الوظيفة وتصدير Word و PDF.</sub></p>

![CVForge in the browser](assets/app.svg)

CVForge runs in one HTML file. There is nothing to install, no account, no server, and your data never leaves the browser. Fill in the form, pick a template, check the score, then download the CV as Word or PDF.

## Features

- **24 templates.** Every one is a single column of plain text with standard fonts, no tables, no images and no text boxes. That is the shape parsers handle best.
- **Live preview.** Pick a template, a color or a text size and the CV changes at once. The same HTML is used for the preview, the Word export and the print.
- **ATS check.** A score out of 100 with the exact points to fix, and the plain text an ATS pulls out of your CV.
- **Job ad match.** Paste the ad you are applying to and see which of its keywords are already in the CV, which are missing, and the coverage percentage.
- **Stronger wording.** Every weak bullet gets a rewrite you can apply in one click, without inventing numbers.
- **Word and PDF.** A real `.docx` built in the browser, and print to PDF from the print dialog. Both keep selectable text.
- **Arabic and English.** The interface and the CV can each be switched. Arabic CVs render right to left.
- **Your data stays local.** It is kept in the browser's local storage, and you can save it to a `.json` file and load it back later.

## How the ATS score works

The check reads the CV as plain text, the way a parser would, and scores eight things. Each has a weight, and the score is the weighted total out of 100.

| Check | Weight | What it looks at |
| --- | --- | --- |
| Contact details | 12 | name, a valid email, a phone number and a city |
| Standard sections | 14 | summary, skills, experience and education, all filled in |
| Achievement bullets | 18 | how many bullets carry a number, and their average length |
| Job keywords | 22 | how much of the job ad's vocabulary is in the CV |
| Length | 8 | word count and page count |
| Dates | 8 | every job has a start date and an end date |
| Layout and parsing | 10 | single column, no tables, no images, standard fonts |
| Wording | 8 | weak openers such as "responsible for", and first person |

**Job keywords** only counts when you paste a job ad. Without one, the other seven checks are rescaled to 100.

| Score | Label |
| --- | --- |
| 85 and up | ATS ready |
| 70 to 84 | Good |
| 50 to 69 | Needs work |
| under 50 | Weak |

The panel shows what to fix next to each check, and a **What the ATS sees** view with the text a parser extracts, so you can see that nothing important is lost.

![The ATS check with a job ad](assets/ats-check.svg)

### Match a job ad

Open **Job description**, paste the ad, then press **Analyze**. Green chips are keywords already in the CV, red ones are missing. Press **Copy missing keywords** and add the ones that are true for you, in your skills or inside a bullet.

Matching is exact word matching with light stemming, so "أخصائي" and "أخصائية" count as the same word, but a synonym does not. Use the words from the ad where they honestly describe what you did.

### Stronger wording

Open **Stronger wording** to see each weak bullet with a rewritten version:

- "Helped organize 6 events" becomes "Organized 6 events".
- "Responsible for managing social media accounts" becomes "Managed social media accounts".
- "Worked on the mobile app launch" becomes "Contributed to the mobile app launch".

Press **Apply** on one bullet, or **Fix all safe fixes**. The rewrite never invents a fact: where a bullet needs a number it is tagged **add a number** and left alone.

## How to use it

### Online

1. Open <https://josam999.github.io/cvforge/>
2. Fill in the sections on the left. On a phone, use the **Edit** and **Preview** tabs.
3. Pick a template and a color, then check the ATS score.
4. Press **Download Word** or **Download PDF**.

### Offline, no install

1. Click **Code**, then **Download ZIP**, and unzip it.
2. Double-click `index.html`. It opens in your browser and works without internet.

### With the Python launcher (optional)

Python 3.8 or newer, no packages:

    python cvforge.py                  # opens http://127.0.0.1:8000
    python cvforge.py --host 0.0.0.0   # lets a phone on the same Wi-Fi open it

### On a phone

Open the link in Chrome or Safari. For PDF, the print window opens: choose **Save as PDF** (on iPhone: Print, then Share, then Save to Files). Word files open in the Word or Google Docs app.

## Arabic and English

- The button at the top right (`عربي` / `English`) switches the whole interface.
- **CV language** switches the headings and the direction of the CV itself, so an Arabic CV reads right to left.
- The ATS check, the keyword matching and the wording suggestions work in both languages.

## Word and PDF

- **Word:** a real `.docx` file, `YourName_CV.docx`, written by the app itself with no libraries. It uses the same headings, dates and bullets as the preview.
- **PDF:** your browser's print to PDF. Choose **Save as PDF** as the destination and turn off headers and footers if you see them.
- **Your data:** **Save data** gives you a small `.json` file, and **Load data** reads it back. Keep it private, it holds your details.

## Files

| File | What it is |
| --- | --- |
| `index.html` | the whole app: form, preview, templates, ATS check, Word and PDF export |
| `cvforge.py` | optional launcher, standard library only |
| `sample-en.json`, `sample-ar.json` | fictional sample data you can load |
| `assets/` | logo, banner and screenshots |
| `LICENSE` | MIT |

## Browser support

Tested in Chrome on desktop. The app uses standard JavaScript features with no build step and no dependencies, so current Edge, Firefox and Safari should work too, but they were not tested. The layout has a phone view with **Edit** and **Preview** tabs; that view was checked at a narrow desktop width, not on a real phone.

## Limitations

- **The ATS score is a model, not a vendor engine.** It follows public guidance on how parsers read a CV. It is not Workday, Greenhouse, Taleo or any other system, and a high score does not guarantee a call back.
- **Keyword matching is literal.** It handles Arabic plurals and the `ال` / `و` prefixes, but it does not know synonyms, so a keyword can show as missing when you meant the same thing in different words.
- **The Word file was not opened in Microsoft Word.** It was generated by the app and checked in LibreOffice for layout and page count. Fonts that are not installed on the reader's machine (Calibri, Cambria, Palatino) fall back to similar fonts, which can shift the line breaks.
- **The PDF is a browser print.** Margins and page breaks can differ slightly between browsers and printers.
- **Not tested on a real phone.** The responsive layout was checked at a narrow width, not on an iPhone or an Android device.
- **The samples are fictional.** The names, companies and numbers in the sample data are made up.

## Keywords

free ATS resume builder · ATS-friendly CV template · CV maker with Word export · resume keyword match against a job ad · ATS score checker · Arabic CV builder (صانع سيرة ذاتية) · CV builder with no signup · offline CV maker · single-column resume template · Word and PDF CV export

## More projects by the same developer

Everything here is free, runs in the browser or on your own machine, and is built by [josam999](https://github.com/josam999).

| Project | What it does | Try it |
| --- | --- | --- |
| **FrameForge** | Type a script, get a finished short video. One Go binary, runs on a phone in Termux. | [repo](https://github.com/josam999/frameforge) |
| **CVForge** | Free ATS-friendly CV builder: 24 templates, ATS score, job-ad keyword match, Word and PDF. | [live](https://josam999.github.io/cvforge/) |
| **FileForge** | Converts files inside the browser: PDF, Word, Excel, images, OCR, PDF tools. Nothing is uploaded. | [live](https://josam999.github.io/fileforge/) |
| **EngForge** | English course from zero to C2 for Arabic speakers, offline in the browser. | [live](https://josam999.github.io/EngForge/) |
| **FrenForge** | French course from zero to C2 for Arabic speakers, with recorded audio. | [live](https://josam999.github.io/FrenForge/) |
| **DownloadForge** | Paste a video link, get the file in any quality or audio only, with the real size of every option. | [live](https://josam999.github.io/DownloadForge/) |

## License

MIT. See [LICENSE](LICENSE).
