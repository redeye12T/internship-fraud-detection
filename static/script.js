document.getElementById("predictForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    const formData = new FormData(this);

    const data = {};

    formData.forEach((value, key) => {
        if (value === "on") {
            data[key] = true;
        } else {
            data[key] = value;
        }
    });

    // Fix unchecked checkboxes
    ["linkedin_presence", "social_media_presence", "verification_status", "Fake_Certificate"].forEach(key => {
        if (!(key in data)) {
            data[key] = false;
        }
    });

    const response = await fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    document.getElementById("result").innerHTML =
        `<h3>${result.Prediction}</h3>
         <p>Fraud Probability: ${result["Fraud Probability"]}%</p>`;
});