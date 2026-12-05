<p align="center"><img src="assets/banner.svg" alt="CVForge"></p>

# CVForge

Free ATS-friendly CV builder. Fill in a form, pick a template, check your CV against a job ad, then download it as **Word** or **PDF**.
Works in English and Arabic, on a phone or a weak computer. Nothing is installed and nothing is uploaded.

**Use it now: https://josam999.github.io/cvforge/**

## What you get

- 24 templates. All are single column, plain text, standard fonts, no tables, no images. This is what applicant tracking systems (ATS) read best.
- **ATS check.** A score out of 100 with the exact points to fix, and the plain text an ATS pulls out of your CV.
- **Job keywords.** Paste a job ad and see which of its keywords are in your CV and which are missing.
- **Stronger wording.** Every weak bullet gets a rewritten version, and one button applies the safe fixes.
- Live preview. Click a template and the CV changes instantly.
- Download Word (.docx) or PDF. Both have real selectable text.
- Arabic and English: the interface and the CV can each be switched. Right-to-left CVs work.
- Pick an accent color and text size.
- Your data stays in your browser. You can also save it to a file and load it later.
- Sample data is fully fictional, so you can see how it works before typing anything.

## How to use it

### 1. Online (easiest, works on a phone)
1. Open https://josam999.github.io/cvforge/
2. Fill in the sections on the left: personal details, summary, skills, experience, education, and so on. On a phone, use the **Edit** and **Preview** tabs at the top.
3. Pick a template and a color in the **Templates** box.
4. Press **Download Word** or **Download PDF**.

### 2. Offline on your computer (no internet, no install)
1. Click the green **Code** button on GitHub, then **Download ZIP**, and unzip it.
2. Double-click `index.html`. It opens in your browser and works without internet.

### 3. With the Python launcher (optional)
You need Python 3.8 or newer. No packages are needed.

    python cvforge.py                  # opens http://127.0.0.1:8000
    python cvforge.py --host 0.0.0.0   # lets a phone on the same Wi-Fi open it

Then open the address it prints (on the phone use your computer's local IP and port 8000).

### 4. On a phone
Open the online link in Chrome or Safari. For PDF, the print window opens: choose **Save as PDF** (on iPhone: Print, then Share, then Save to Files). Word files open in the Word or Google Docs app.

## Saving your CV

- **Word:** press **Download Word**. You get `YourName_CV.docx`.
- **PDF:** press **Download PDF**. A print window opens. Choose **Save as PDF** as the destination, turn off "Headers and footers" if you see them, then Save.
- **Your data:** press **Save data** to get a small `.json` file. Press **Load data** later to continue editing. Keep the file private, it has your details.

## Switching template, color and language

- **Template:** click any thumbnail in **Templates**. The preview updates at once.
- **Color:** click one of the color dots next to **Color**.
- **CV language:** the **CV language** box switches the CV headings and direction between English and Arabic.
- **Interface language:** the button at the top right (`عربي` / `English`) switches the whole interface.
- **Text size:** S, M or L to fit more or less on one page.

## Check your CV before you send it

Open the **ATS check** box above the preview. It scores the CV out of 100 the way an applicant tracking system reads it, then lists what to fix:

- **Contact details:** name, email, phone and city.
- **Standard sections:** summary, skills, experience and education, under headings an ATS knows.
- **Achievement bullets:** how many bullets carry a number.
- **Job keywords:** only counted once you paste a job ad (see below).
- **Length:** word count and pages.
- **Dates:** every job has a start and an end date.
- **Layout and parsing:** single column, no tables, no images, standard fonts.
- **Wording:** weak openers ("responsible for", "helped with") and first person.

Under **What the ATS sees** you get the plain text a parser pulls out of your CV, so you can see that nothing important is lost.

### Match the job ad

1. Open **Job description** inside the ATS check.
2. Paste the ad, or press **Sample job ad** to try it with a made-up one.
3. Press **Analyze**. Green chips are keywords you already have, red ones are missing. **Copy missing keywords** copies the red ones.

Add only the keywords that are true for you, in your skills or inside a bullet.

### Stronger wording

Open **Stronger wording**. Each weak bullet shows the problem and a rewritten version, for example "Helped organize 6 events" becomes "Organized 6 events". Press **Apply** on one bullet, or **Fix all safe fixes** for all of them at once.

The rewrite never invents facts. Where a bullet needs a number it says **add a number** instead of making one up.

## Tips for ATS

- Use the simple templates (Classic, Minimal, Plain Bold, Corporate) when you are unsure.
- Aim for a score of 85 or more before you send the CV, and for a keyword match of 60% or more for the job you want.
- Put the job title you want near your name. Use the same words as the job post in your skills and achievements.
- Keep dates in one format. Start achievements with a verb and add numbers.
- Send Word or PDF as the job post asks. Both files keep real text.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The whole app (runs in the browser) |
| `cvforge.py` | Optional launcher, standard library only |
| `sample-en.json`, `sample-ar.json` | Fictional sample data you can load |
| `assets/` | Logo and banner |

## License
MIT
