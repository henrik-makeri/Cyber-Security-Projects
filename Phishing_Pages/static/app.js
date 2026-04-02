// Getting the main elements from the page first.
const form = document.getElementById("awareness-form");
const result = document.getElementById("result");
const message = document.getElementById("message");
const flags = document.getElementById("flags");

form.addEventListener("submit", async function (event) {
    // Stop the page from reloading when the form is submitted.
    event.preventDefault();

    const emailInput = document.getElementById("email");
    const passwordInput = document.getElementById("password");

    const email = emailInput.value.trim();
    const password = passwordInput.value;

    // This project is only a demo, so both fields just need fake values.
    if (!email || !password) {
        alert("Enter fake demo values in both fields.");
        return;
    }

    const response = await fetch("/api/awareness-check", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            email: email,
            password: password
        })
    });

    const data = await response.json();

    // Show the result section after the server replies.
    message.textContent = data.message + " Email preview: " + data.email_preview;
    flags.innerHTML = "";

    for (let i = 0; i < data.red_flags.length; i++) {
        const item = document.createElement("li");
        item.textContent = data.red_flags[i];
        flags.appendChild(item);
    }

    result.classList.remove("hidden");
    form.reset();
});
