export async function fetchAlerts() {
  const response = await fetch("http://localhost:5000/alerts");
  return response.json();
}
