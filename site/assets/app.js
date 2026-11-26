const apiEndpoint = "/api/status.json";
const reportPage = "/admin/reports/2026.html";

fetch(apiEndpoint)
  .then(response => response.json())
  .then(data => console.log("Lab Status:", data.status))
  .catch(error => console.log("Request failed:", error));

console.log("Report path:", reportPage);
