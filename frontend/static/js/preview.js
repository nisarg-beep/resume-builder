const container = document.getElementById("resume-preview");
const downloadBtn = document.getElementById("download-btn");
const data = JSON.parse(localStorage.getItem("resume_data"));

const r = data.resume_data;

container.innerHTML = `
  <div class="resume-card">

    <div class="resume-header">
      <h1 class="resume-name">${r.full_name}</h1>
      <div class="resume-contact">
        <span>✉ ${r.email}</span>
        <span>📞 ${r.phone}</span>
        <span>📍 ${r.location}</span>
      </div>
    </div>

    <div class="resume-section">
      <p class="section-label">Summary</p>
      <p class="section-content">${r.summary}</p>
    </div>

    <div class="resume-section">
      <p class="section-label">Skills</p>
      <div class="skills-list">
        ${r.skills.map(skill => `<span class="skill-pill">${skill}</span>`).join("")}
      </div>
    </div>

    <div class="resume-section">
      <p class="section-label">Experience</p>
      <p class="section-content">${r.experience}</p>
    </div>

    <div class="resume-section">
      <p class="section-label">Projects</p>
      <div class="project-entry">
        <p class="section-content">${r.projects}</p>
      </div>
    </div>

    <div class="resume-section">
      <p class="section-label">Education</p>
      <p class="section-content">${r.education}</p>
    </div>

  </div>
`;

downloadBtn.addEventListener("click", () => {
  window.location.href = "/resume/download/" + data.pdf_path;
});