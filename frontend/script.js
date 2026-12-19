
const form = document.getElementById("analyze-form");

const fileInput = document.getElementById("resume-file");

const fileName = document.getElementById("file-name");

const analyzeButton = document.getElementById("analyze-button");

const statusMessage = document.getElementById("status-message");

const resultsContainer = document.getElementById("results-container");


// Display selected file name

fileInput.addEventListener("change", function () {

    if (fileInput.files.length > 0) {
        fileName.textContent = fileInput.files[0].name;
    } else {
        fileName.textContent = "No file selected";
    }

});


// Submit the analysis form

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const file = fileInput.files[0];

    const jobDescription = document.getElementById("job-description").value;


    if (!file) {
        statusMessage.textContent = "Please select a PDF file.";
        return;
    }

    if (file.type !== "application/pdf") {
        statusMessage.textContent = "Please upload a PDF file.";
        return;
    }


    // Prepare data for FastAPI

    const formData = new FormData();

    formData.append("file", file);

    formData.append("job_description", jobDescription);


    // Show loading message

    analyzeButton.disabled = true;

    analyzeButton.textContent = "Analyzing...";

    statusMessage.textContent = "Please wait, analyzing your resume...";

    resultsContainer.innerHTML = "";


    try {

        const response = await fetch("http://127.0.0.1:8000/analyze", {
            method: "POST",
            body: formData
        });


        const data = await response.json();


        if (!response.ok) {
            throw new Error(data.detail || "Analysis failed.");
        }


        displayResults(data.analysis);

        statusMessage.textContent = "Analysis completed successfully!";

    }

    catch (error) {

        statusMessage.textContent = "Error: " + error.message;

    }

    finally {

        analyzeButton.disabled = false;

        analyzeButton.textContent = "Analyze My Resume →";

    }

});


// Display analysis results

function displayResults(analysis) {

    resultsContainer.innerHTML = `

        <div class="result-card">

            <h3>Resume Match Score</h3>

            <div class="score">
                ${analysis.match_score}%
            </div>

            <p>${analysis.score_reason}</p>

        </div>


        <div class="result-card">

            <h3>Matching Skills</h3>

            <ul>
                ${analysis.matching_skills.map(skill => `<li>${skill}</li>`).join("")}
            </ul>

        </div>


        <div class="result-card">

            <h3>Missing Skills</h3>

            <ul>
                ${analysis.missing_skills.map(skill => `<li>${skill}</li>`).join("")}
            </ul>

        </div>


        <div class="result-card">

            <h3>Strengths</h3>

            <ul>
                ${analysis.strengths.map(item => `<li>${item}</li>`).join("")}
            </ul>

        </div>


        <div class="result-card">

            <h3>Suggestions</h3>

            <ul>
                ${analysis.suggestions.map(item => `<li>${item}</li>`).join("")}
            </ul>

        </div>

    `;

}
