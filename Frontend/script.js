document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("evaluationForm");
    const valuebox = document.getElementById("predictedValue"); // Select the value box

    form.addEventListener("submit", (e) => {
        e.preventDefault(); // Prevent page reload

        const playerData = {
            height: Number(document.getElementById("height").value),
            age: Number(document.getElementById("age").value),
            ball_control: Number(document.getElementById("ball_control").value),
            fk_acc: Number(document.getElementById("fk_acc").value),
            defending: Number(document.getElementById("defending").value),
            passing: Number(document.getElementById("passing").value),
            goalkeeping: Number(document.getElementById("goalkeeping").value),
            pace: Number(document.getElementById("pace").value),
            attacking: Number(document.getElementById("attacking").value)
        };

        console.log("Collected Player Data:", playerData);

        // Send to FastAPI
        fetch("http://127.0.0.1:8000/collect-data", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(playerData)
        })
        .then(res => res.json())
        .then(data => {
            console.log("Server response:", data);
            // Update value in the DOM
            valuebox.innerHTML = `$${data.predicted_value.toLocaleString()}`;
        })
        .catch(err => {
            console.error(err);
            valuebox.innerHTML = "<p style='color:red;'>Error fetching prediction.</p>";
        });
    });
});
