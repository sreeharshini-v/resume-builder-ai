const fieldIds = ["name","jobTitle","email","phone","location","linkedin","summary","experience","education","skills","projects","certifications"];
const getData = () => ({
  personal: Object.fromEntries(["name","jobTitle","email","phone","location","linkedin"].map(k => [k, document.getElementById(k).value.trim()])),
  ...Object.fromEntries(["summary","experience","education","skills","projects","certifications"].map(k => [k, document.getElementById(k).value.trim()]))
});
const statusEl = document.getElementById("status");
async function saveResume() {
  const payload = {id: document.getElementById("resumeId").value || null,
    title: document.getElementById("title").value.trim() || "My Resume", data: getData()};
  statusEl.textContent = "Saving...";
  try {
    const response = await fetch("/api/resumes", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Could not save resume");
    document.getElementById("resumeId").value = result.id;
    statusEl.textContent = "✓ Resume saved successfully.";
    return result.id;
  } catch (e) { statusEl.textContent = e.message; return null; }
}
document.getElementById("saveBtn").addEventListener("click", saveResume);
document.getElementById("previewBtn").addEventListener("click", async () => {
  const id = await saveResume();
  if (id) window.location.href = `/resume/${id}/preview`;
});
document.querySelectorAll(".ai-button").forEach(button => button.addEventListener("click", async () => {
  const target = document.getElementById(button.dataset.target);
  if (!target.value.trim()) { statusEl.textContent = "Add some text first, then ask AI to improve it."; return; }
  button.disabled = true; button.textContent = "✦ Working...";
  try {
    const response = await fetch("/api/ai/improve", {method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({text:target.value,task:button.dataset.task})});
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "AI request failed");
    target.value = result.result;
    statusEl.textContent = "AI suggestion added. Please review it for accuracy.";
  } catch(e) { statusEl.textContent = e.message; }
  finally { button.disabled = false; button.textContent = "✦ Improve with AI"; }
}));
