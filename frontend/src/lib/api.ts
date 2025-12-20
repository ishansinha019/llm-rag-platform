const API_BASE_URL = "http://localhost:8000";

export async function postChat(question: string) {
  const response = await fetch(`${API_BASE_URL}/chat`, {
    method: "POST",
    credentials: "include", // future-proof for HTTPOnly cookies
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ question }),
  });

  if (!response.ok) {
    throw new Error("Failed to get response from server");
  }

  return response.json() as Promise<{ answer: string }>;
}
