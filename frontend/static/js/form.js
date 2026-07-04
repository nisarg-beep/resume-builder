const form = document.getElementById("resume-form");
const loadingOverlay = document.getElementById("loading-overlay");

// ─── Validation Rules ────────────────────────────────────────────────────────

const validators = {
  full_name: (value) => {
    if (!value.trim()) return "Full name is required.";
    if (/[^a-zA-Z\s]/.test(value)) return "Name should only contain letters.";
    return null;
  },

  email: (value) => {
    if (!value.trim()) return "Email is required.";
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) return "Enter a valid email address.";
    return null;
  },

  phone: (value) => {
    if (!value.trim()) return "Phone number is required.";
    if (!/^\d{10}$/.test(value)) return "Phone number must be exactly 10 digits.";
    return null;
  },

  location: (value) => {
    if (!value.trim()) return "Location is required.";
    return null;
  },

  education: (value) => {
    if (!value.trim()) return "Education details are required.";
    return null;
  },

  skills: (value) => {
    if (!value.trim()) return "Please enter at least one skill.";
    return null;
  },

  experience: (value) => {
    if (!value.trim()) return "Experience details are required.";
    return null;
  },

  projects: (value) => {
    if (!value.trim()) return "Project details are required.";
    return null;
  },
};

// ─── Error Display Helpers ───────────────────────────────────────────────────

function showError(input, message) {
  input.classList.add("input-error");
  const errorSpan = input.nextElementSibling;
  if (errorSpan && errorSpan.classList.contains("error-msg")) {
    errorSpan.textContent = message;
  }
}

function clearError(input) {
  input.classList.remove("input-error");
  const errorSpan = input.nextElementSibling;
  if (errorSpan && errorSpan.classList.contains("error-msg")) {
    errorSpan.textContent = "";
  }
}

// ─── Real-time Field Validation ──────────────────────────────────────────────

function attachLiveValidation() {
  Object.keys(validators).forEach((fieldName) => {
    const input = form.querySelector(`[name="${fieldName}"]`);
    if (!input) return;

    input.addEventListener("input", () => {
      const error = validators[fieldName](input.value);
      error ? showError(input, error) : clearError(input);
    });

    input.addEventListener("blur", () => {
      const error = validators[fieldName](input.value);
      error ? showError(input, error) : clearError(input);
    });
  });
}

// ─── Full Form Validation on Submit ─────────────────────────────────────────

function validateAll(formData) {
  let isValid = true;

  Object.keys(validators).forEach((fieldName) => {
    const input = form.querySelector(`[name="${fieldName}"]`);
    if (!input) return;

    const error = validators[fieldName](formData.get(fieldName) || "");
    if (error) {
      showError(input, error);
      isValid = false;
    } else {
      clearError(input);
    }
  });

  return isValid;
}

// ─── Build Payload ───────────────────────────────────────────────────────────

function buildPayload(formData) {
  return {
    full_name:     formData.get("full_name"),
    email:         formData.get("email"),
    phone:         formData.get("phone"),
    location:      formData.get("location"),
    education:     formData.get("education"),
    skills:        formData.get("skills").split(",").map((s) => s.trim()),
    experience:    formData.get("experience"),
    projects:      formData.get("projects"),
    template_name: formData.get("template_name"),
  };
}

// ─── Form Submit ─────────────────────────────────────────────────────────────

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const formData = new FormData(form);

  if (!validateAll(formData)) {
    return; // Stop submission if validation fails
  }

  loadingOverlay.classList.remove("hidden");

  try {
    const response = await fetch("/resume/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(buildPayload(formData)),
    });

    if (!response.ok) throw new Error("Resume generation failed.");

    const data = await response.json();
    localStorage.setItem("resume_data", JSON.stringify(data));
    window.location.href = "/preview";

  } catch (error) {
    console.error(error);
    loadingOverlay.classList.add("hidden");
    alert("Failed to generate resume. Please try again.");
  }
});

// ─── Init ─────────────────────────────────────────────────────────────────────

attachLiveValidation();