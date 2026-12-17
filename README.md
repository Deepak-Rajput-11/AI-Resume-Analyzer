# AI Resume Analyzer

An NLP and Machine Learning-powered application that analyzes resumes against job descriptions to help candidates understand their relevance to specific job opportunities.

## Overview

AI Resume Analyzer is a web application that evaluates how well a resume matches a particular job description or predefined job role.

The application extracts text from PDF resumes, processes job requirements, identifies matching and missing skills, and calculates resume-to-job relevance scores.

It combines traditional NLP techniques, keyword-based skill matching, and semantic similarity to provide a more comprehensive resume analysis.

Users can also receive skill-specific improvement suggestions based on the skills missing from their resumes.

## Features

- Upload resumes in PDF format.
- Extract and preprocess text from PDF resumes.
- Analyze resumes against custom job descriptions.
- Select from 20 predefined job roles.
- Extract skills using keyword matching, regular expressions, and skill aliases.
- Identify matching and missing skills.
- Display matching and missing skills by category.
- Calculate skill match percentage with alternative skill-group handling.
- Calculate TF-IDF-based text similarity.
- Calculate semantic similarity using Sentence Transformers.
- Generate skill-specific resume improvement suggestions.
- Validate user inputs on both frontend and backend.
- Display analysis results through an interactive web interface.
- Provide loading feedback during resume analysis.
- Handle invalid uploads and backend errors.

## Screenshots

### Dashboard

![AI Resume Analyzer Dashboard](screenshots/dashboard.png)

### Analysis Results

![Analysis Scores and Skills](screenshots/analysis-results-1.png)

### Improvement Suggestions

![Missing Skills and Improvement Suggestions](screenshots/analysis-results-2.png)

## Technology Stack

| Technology            | Purpose                                    |
| --------------------- | ------------------------------------------ |
| Python                | Core programming language                  |
| Flask                 | Backend framework                          |
| HTML, CSS, JavaScript | Frontend development                       |
| PyMuPDF               | PDF text extraction                        |
| Regular Expressions   | Skill extraction and text matching         |
| Scikit-learn          | TF-IDF vectorization and cosine similarity |
| Sentence Transformers | Semantic embeddings and similarity         |
| Pytest                | Automated testing                          |
| Git & GitHub          | Version control                            |
| Gunicorn              | Production WSGI server                     |

## Project Architecture

The application is organized around three main components:

1. **Frontend:** Handles resume uploads, job description input, predefined job role selection, and analysis result presentation.
2. **Backend:** Handles application requests, file validation, temporary file management, and communication between components.
3. **NLP/ML Engine:** Processes resume and job description text, extracts skills, calculates matching scores, and generates improvement suggestions.

## Development Progress

### Day 1 — Initial Setup

- Defined project architecture and technology stack.
- Created and activated a Python virtual environment.
- Installed Flask.
- Created the initial Flask application.
- Tested the application using a local development server.
- Created the initial project folder structure.
- Added `requirements.txt` and `.gitignore`.
- Initialized Git and connected the project to GitHub.
- Created the initial Git commit and pushed it to GitHub.
- Created the initial project README.

### Day 2 — PDF Extraction & Text Preprocessing

- Installed PyMuPDF for PDF text extraction.
- Implemented PDF text extraction using PyMuPDF.
- Added support for extracting text from multiple pages.
- Created a text preprocessing module.
- Implemented whitespace normalization to clean extracted text.
- Tested the extraction and preprocessing pipeline using a sample resume.

### Day 3 — Skill Extraction & Matching

- Implemented job description preprocessing.
- Created a keyword-based skill extraction module.
- Created a centralized skill collection for reusable skill detection.
- Implemented skill matching between resume and job description skills.
- Added identification of matching and missing skills.
- Implemented skill match percentage calculation.
- Created and executed tests for skill extraction and skill matching.

### Day 4 — Analysis Pipeline & Input Validation

- Created a central analysis module to coordinate existing processing components.
- Integrated resume PDF extraction and text preprocessing.
- Integrated job description processing and skill extraction.
- Implemented combined resume and job description skill analysis.
- Improved skill extraction accuracy using regular expressions and word boundaries.
- Added input validation for missing resume paths, nonexistent PDF files, and empty job descriptions.
- Tested the complete analysis pipeline and validation cases successfully.

### Day 5 — TF-IDF & Text Similarity

- Installed Scikit-learn for NLP-based text similarity analysis.
- Implemented TF-IDF vectorization to convert resume and job description text into numerical representations.
- Implemented cosine similarity to measure textual similarity between documents.
- Created a dedicated text similarity module.
- Integrated text similarity calculation into the central resume analysis pipeline.
- Tested the complete analyzer with both skill matching and text similarity calculations.

### Day 6 — Semantic Similarity with Sentence Transformers

- Installed Sentence Transformers for semantic text analysis.
- Explored sentence embeddings and their role in understanding textual meaning.
- Integrated the pretrained `all-MiniLM-L6-v2` model.
- Implemented semantic similarity using sentence embeddings and cosine similarity.
- Created a dedicated semantic similarity module.
- Integrated semantic similarity into the central resume analysis pipeline.
- Tested the complete analyzer with skill matching, TF-IDF similarity, and semantic similarity.

### Day 7 — Flask Backend & Request Handling

- Reviewed the existing Flask application structure.
- Explored Flask routes and HTTP POST requests.
- Created an `/analyze` POST route to receive resume uploads and job description text.
- Used Flask's `request.files` to retrieve uploaded resume files.
- Used Flask's `request.form` to retrieve job description input.
- Introduced the connection between Flask routes and the central resume analyzer.

### Day 8 — Flask Backend Integration

- Implemented temporary PDF file handling for uploaded resumes.
- Connected the Flask `/analyze` POST route to the central `analyze_resume()` function.
- Integrated resume upload and job description input handling.
- Implemented temporary file cleanup after analysis.
- Returned analysis results as JSON responses.
- Installed Requests for backend route testing.
- Created a Flask route test to submit PDF resumes and job descriptions.
- Successfully tested the complete Flask-to-analyzer workflow.

### Day 9 — Backend Validation & Error Handling

- Added validation for missing resume and job description inputs.
- Implemented uploaded filename validation.
- Restricted resume uploads to PDF file extensions.
- Added empty-file validation.
- Implemented exception handling for unexpected resume analysis errors.
- Ensured temporary uploaded files are cleaned up after analysis.
- Created and executed tests for invalid backend inputs using Flask's test client.
- Successfully tested missing resume, missing job description, non-PDF uploads, and empty files.

### Day 10 — Frontend Integration

- Created the HTML frontend form for uploading resumes and entering job descriptions.
- Connected the frontend with the Flask backend using JavaScript and Fetch API.
- Used FormData to send the resume PDF and job description to the `/analyze` endpoint.
- Received the backend response as JSON.
- Displayed the analysis results on the webpage:
  - Skill Match Percentage
  - Text Similarity
  - Semantic Similarity
  - Matching Skills
  - Missing Skills
- Successfully tested frontend-to-backend integration.

### Day 11 — Frontend Styling

- Connected the frontend with a CSS stylesheet.
- Styled the page background, form container, labels, textarea and button.
- Added hover styling to the Analyze Resume button.
- Styled the analysis results container.
- Improved the readability and layout of the displayed analysis results.
- Tested the UI successfully in the browser.

### Day 12 — Frontend Validation and Error Handling

- Added frontend validation to check whether a resume is uploaded.
- Added validation to ensure the job description is not empty or whitespace-only.
- Prevented form submission when required inputs are missing.
- Added frontend handling for unsuccessful backend HTTP responses.
- Displayed backend error messages directly in the results section.
- Successfully tested frontend validation and normal analysis flow.

### Day 13 — Frontend Loading State & Lazy Model Loading

- Added a loading state during resume analysis.
- Disabled the Analyze Resume button while processing.
- Displayed loading feedback to the user during analysis.
- Implemented lazy loading for the Sentence Transformers model to improve Flask startup time.
- Reused the loaded model for subsequent analyses.
- Verified loading behavior and resume analysis functionality.

### Day 14 — Resume Improvement Suggestions

- Created a dedicated suggestion generator module.
- Implemented rule-based suggestions using missing resume skills.
- Integrated suggestion generation into the central analysis pipeline.
- Connected suggestions to the frontend.
- Displayed improvement suggestions alongside analysis results.
- Successfully tested suggestion generation and frontend integration.

### Day 15 — Skill-Specific Improvement Suggestions

- Improved the rule-based suggestion generator with skill-specific recommendations.
- Added a dictionary to map recognized skills to relevant improvement suggestions.
- Implemented fallback suggestions for skills without predefined recommendations.
- Tested skill-specific suggestions through the frontend.

### Day 16 — Unit Testing with Pytest

- Created unit tests for the suggestion generator.
- Tested skill-specific suggestions for known skills.
- Tested fallback suggestions for unknown skills.
- Tested empty missing-skills input.
- Installed and configured Pytest in the project environment.
- Successfully executed all 3 tests using `python -m pytest`.

**Result:** All 3 tests passed.

### Day 17 — Analyzer Integration Testing

- Created automated tests for the complete resume analyzer.
- Verified the expected result structure and data types.
- Tested invalid resume file paths.
- Tested empty and whitespace-only job descriptions.
- Used Pytest to execute all analyzer integration tests.

**Result:** All 3 tests passed.

### Day 18 — Backend Testing and API Integration

- Converted Flask validation checks into automated Pytest tests.
- Converted manual API testing into automated Flask test-client testing.
- Verified the `/analyze` route without starting the Flask development server.
- Executed the complete project test suite.
- Verified analyzer integration, validation, and suggestion generation.

**Result:** All 11 tests passed in 19.60 seconds.

### Day 19 — Backend Security and File Validation

- Added a 10 MB maximum request size limit.
- Added custom error handling for oversized requests (413).
- Added PDF file extension validation.
- Added empty file validation.
- Added PDF signature validation to reject files that are not genuine PDFs.
- Improved upload validation before resume analysis.
- Added automated tests for oversized and invalid PDF uploads.

**Testing:** All 13 automated tests passed using `python -m pytest -v`.

### Day 20 — Frontend Redesign (Part 1)

- Redesigned the application interface with a modern layout.
- Added a navigation bar, hero section, analyzer card, and footer.
- Improved PDF upload area with visual file-selection confirmation.
- Added responsive CSS for smaller screens.
- Redesigned analysis results with score cards and progress bars.
- Added separate sections for matching skills, missing skills, and improvement suggestions.
- Added HTML escaping in JavaScript for safer results rendering.

**Frontend:** HTML, CSS, JavaScript

**Status:** Initial frontend redesign completed. Dashboard layout improvements continued in the next session.

### Day 21 — Dashboard Layout Refinement

- Refined the dashboard into a balanced two-column layout.
- Improved spacing and alignment between the analyzer and results panels.
- Adjusted the hero section and dashboard dimensions.
- Optimized the desktop layout for shorter screen heights.
- Removed unnecessary page scrolling while preserving the existing design.
- Improved the overall desktop viewing experience.

**Frontend:** HTML, CSS, JavaScript

**Status:** Dashboard layout refinement completed.

### Day 22 — Technical Audit & Analysis Review

- Reviewed the existing resume analysis pipeline.
- Inspected skill database and skill extraction logic.
- Evaluated job description preprocessing and skill matching.
- Reviewed TF-IDF and semantic similarity implementations.
- Examined the improvement suggestion generator.
- Identified potential improvements in skill coverage, matching accuracy, similarity interpretation, and suggestion quality.
- Prepared an improvement roadmap for the remaining development phase.

**Focus:** Backend Analysis Review

**Status:** Technical audit completed.

### Day 23 — Skill Database & Extraction Improvements

- Expanded the skill database into 10 categorized groups.
- Introduced skill aliases and canonical skill mapping.
- Updated skill extraction to support aliases and prevent duplicate results.
- Added automated tests for skill extraction.
- Integrated categorized matching and missing skills into the analyzer.
- Updated the frontend to display categorized skill results.
- Tested the analyzer using a Junior Python Developer job description.
- Verified the existing test suite with 18 passing tests.

**Focus:** Skill Database, Extraction & Integration

**Status:** Core improvements completed. Further matching improvements continued in subsequent sessions.

### Day 24 — Skill Matching, Scoring & UI Improvements

- Improved skill extraction to prevent overlapping skill matches.
- Introduced explicitly defined alternative skill groups.
- Updated skill matching to recognize equivalent alternatives.
- Modified match percentage calculation to count alternative groups as one requirement.
- Improved missing skill reporting for alternative requirements.
- Refined categorized skill badges, spacing, and styling in the frontend.
- Added automated tests for skill matching and alternative groups.
- Verified the complete test suite with 24 passing tests.

**Focus:** Skill Matching, Scoring & UI Refinement

**Status:** Completed.

### Day 25 — Alternative Skill Matching Edge-Case Fix

- Identified an issue where alternative skills could appear twice in matching results.
- Updated the skill matcher to prevent duplicate matching entries.
- Added an automated test for duplicate alternative-skill matches.
- Verified alternative matching and missing-skill handling.
- Verified the complete test suite with 25 passing tests.

**Focus:** Skill Matching Reliability & Edge-Case Testing

**Status:** Completed.

### Day 26 — Skill-Specific Improvement Suggestions

- Expanded custom suggestions for additional skills in the skill database.
- Added practical guidance for Django, PostgreSQL, NumPy, and Pytest.
- Preserved generic fallback suggestions for unsupported skills.
- Added automated tests for skill-specific suggestions.
- Verified the complete test suite with 29 passing tests.

**Focus:** Improvement Suggestions & Test Coverage

**Status:** Completed.

### Day 27 — Complete Skill-Specific Improvement Suggestions

- Expanded custom improvement suggestions to cover all 69 skills in the skill database at that stage.
- Added practical resume guidance across all 10 skill categories.
- Removed duplicate Django suggestion entry.
- Preserved generic fallback suggestions for unsupported skills.
- Added automated tests for complete skill coverage and multiple skill categories.
- Verified the complete test suite with 31 passing tests.

**Focus:** Suggestion Generator Enhancement & Test Coverage

**Status:** Completed.

### Day 28 — Role-Based Resume Analysis

- Added an initial job role database with predefined requirements for Junior Python Developer.
- Updated job description processing to support both custom job descriptions and predefined job roles.
- Integrated role-based analysis into the analyzer and Flask backend.
- Added a job role selector to the frontend.
- Updated frontend JavaScript to handle custom JD and role-based submissions.
- Added validation for missing and unknown job roles.
- Added automated tests for job roles, JD processing, analyzer integration, and Flask routes.
- Verified the complete test suite with 44 passing tests.

**Focus:** Role-Based Analysis & Frontend Integration

**Status:** Completed.

### Day 29 — Expanded Job Role Database & Analysis Improvements

- Expanded predefined job roles from 1 to 20 across software development, web development, data, AI/ML, testing, cloud, and database domains.
- Added standardized job descriptions for all predefined roles while preserving their required skill lists.
- Expanded the skill database to support all role requirements.
- Added custom improvement suggestions for newly supported skills.
- Updated the frontend role selector with all 20 job roles.
- Fixed similarity consistency between custom job descriptions and predefined role analysis when both use the same description.
- Improved skill matching to prevent overlapping requirements from being counted separately.
- Added alternative skill grouping for Data Structures and Data Structures and Algorithms.
- Added and verified automated tests for role registration, skill compatibility, role lookup, and job description processing.
- Verified the complete test suite with 47 passing tests.
- Tested custom JD and predefined role analysis through the actual web interface.

**Focus:** Job Role Expansion, Skill Matching & Similarity Consistency

**Status:** Completed.

## Installation & Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Deepak-Rajput-11/AI-Resume-Analyzer.git
   ```

2. Navigate to the project directory:

   ```bash
   cd AI-Resume-Analyzer
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the Flask application:

   ```bash
   python app.py
   ```

6. Open the application at:

   `http://127.0.0.1:5000/`

## Live Demo

**Live Application:** https://ai-resume-analyzer-5hkr.onrender.com

The application is deployed on Render.

### Deployment Note

The free Render instance has limited memory (512 MB). Therefore, semantic similarity is disabled on the live deployment to prevent memory-related crashes.

- Skill Match: Available
- Text Similarity: Available
- Semantic Similarity: Available locally, disabled on the free deployment.

Semantic similarity continues to work in the local development environment.

## Project Status

The AI Resume Analyzer is a completed full-stack NLP and Machine Learning project.

It supports PDF resume uploads, text extraction and preprocessing, keyword-based skill extraction, skill aliases, categorized skill matching, and identification of matching and missing requirements.

Users can analyze resumes against custom job descriptions or choose from 20 predefined job roles. The application calculates skill match percentage, TF-IDF-based text similarity, and semantic similarity using Sentence Transformers.

It also generates skill-specific improvement suggestions based on missing skills and provides a web interface with frontend validation, error handling, and loading feedback.

The Flask backend, frontend, and NLP/ML components are fully integrated and deployed.

**Automated Testing:** 47 passing tests.

**Deployment:** Live on Render.

**Project Status:** Completed.
