console.log("SkinWise AI JavaScript is connected!");
const API_URL = "http://127.0.0.1:8000";

// USER REGISTRATION
console.log("Registration form handler loaded");
document.getElementById("registerForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const userData = {
        full_name: document.getElementById("fullName").value,
        email: document.getElementById("registerEmail").value,
        password: document.getElementById("registerPassword").value,
        age: document.getElementById("age").value
            ? Number(document.getElementById("age").value)
            : null
    };

    try {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(userData)
        });

        const result = await response.json();

        document.getElementById("registerMessage").textContent =
            response.ok
                ? "Registration successful! Please log in."
                : result.detail || "Registration failed.";

        if (response.ok) {
            document.getElementById("registerForm").reset();
        }

    } catch (error) {
        document.getElementById("registerMessage").textContent =
            "Cannot connect to server. Please start FastAPI.";
    }
});


// USER LOGIN
console.log("Login form handler loaded");
document.getElementById("loginForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const loginData = {
        email: document.getElementById("loginEmail").value,
        password: document.getElementById("loginPassword").value
    };

    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(loginData)
        });

        const result = await response.json();

        if (response.ok) {
            localStorage.setItem("access_token", result.access_token);

            alert("Login successful! Welcome to SkinWise AI.");

            window.location.href = "dashboard.html";
        }
        else {
            document.getElementById("loginMessage").textContent =
                result.detail || "Invalid email or password.";
        }

    } catch (error) {
        document.getElementById("loginMessage").textContent =
            "Cannot connect to server. Please start FastAPI.";
    }
});

