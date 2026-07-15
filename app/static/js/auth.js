const togglePassword = document.getElementById("togglePassword");
const passwordField = document.getElementById("password");

if (togglePassword && passwordField) {
    togglePassword.addEventListener("click", function () {
        if (passwordField.type === "password") {
            passwordField.type = "text";
            togglePassword.setAttribute("data-lucide", "eye-off");
        } else {
            passwordField.type = "password";
            togglePassword.setAttribute("data-lucide", "eye");
        }
        lucide.createIcons();
    });
}

if (passwordField) {
    passwordField.addEventListener("input", function () {
        if (this.value.length < 8) {
            this.style.borderColor = "#DC2626";
        } else {
            this.style.borderColor = "#16A34A";
        }
    });
}
