// LOGIN AND REGISTRATION TABS
const tabs = document.querySelectorAll(".tab");
tabs.forEach(tab => {
    tab.addEventListener("click", () => {
        document.querySelectorAll(".tab").forEach(t =>
            t.classList.remove("active")
        );
        tab.classList.add("active");
        document.querySelectorAll("#login-box, #register-box")
            .forEach(form => form.classList.add("hidden"));
        document.getElementById(tab.dataset.target)
            .classList.remove("hidden");
    });
});
// SELECT BANKING OFFER
function selectOffer(product) {
    const select = document.getElementById("productSelect");
    select.value = product;
    document.getElementById("enquiry")
        .scrollIntoView({ behavior: "smooth" });
}
// ML PREDICTION
const predictionForm =
    document.getElementById("predictionForm");
if (predictionForm) {
    predictionForm.addEventListener("submit", async function(event) {
        event.preventDefault();
        const formData = new FormData(predictionForm);
        const customer = {};
        for (const [key, value] of formData.entries()) {
            customer[key] = value;
            if ([
                "age", "campaign", "pdays", "previous",
                "emp.var.rate", "cons.price.idx",
                "cons.conf.idx", "euribor3m", "nr.employed"
            ].includes(key)) {

                customer[key] = Number(value);
            }
        }
        const resultBox =
            document.getElementById("predictionResult");
        resultBox.innerHTML = "Processing prediction...";
        try {
            const response = await fetch("/predict", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(customer)
            });
            const result = await response.json();
            if (!response.ok) {
                throw new Error(result.error || "Prediction failed");
            }
            resultBox.innerHTML = `
                <h3>Prediction Result</h3>
                <p>
                    Subscription Prediction:
                    <strong>${result.prediction}</strong>
                </p>
                <p>
                    Probability of Yes:
                    ${result.yes_probability}%
                </p>
                <p>
                    Probability of No:
                    ${result.no_probability}%
                </p>
                <small>
                    This is an educational model estimate,
                    not a banking decision.
                </small>
            `;
        } catch (error) {
            resultBox.innerHTML =
                `<p class="error">${error.message}</p>`;
        }
    });
}