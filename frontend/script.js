const analyzeButton = document.getElementById("analyzeButton");
const inquiryInput = document.getElementById("inquiry");

analyzeButton.addEventListener("click", function() {
    const inquiry = inquiryInput.value.trim();

    if (inquiry === "") {
        alert("Please enter a property inquiry.");
        return;
    }

    document.getElementById("location").textContent = "Location: Mannheim";
    document.getElementById("budget").textContent = "Budget: €350.000";
    document.getElementById("timeline").textContent = "Timeline: 3 Months";
    document.getElementById("score").textContent = "Lead Score: 100";
    document.getElementById("missingInformation").textContent = "Missing Information: None";
    document.querySelector(".results").style.display = "block";
});

