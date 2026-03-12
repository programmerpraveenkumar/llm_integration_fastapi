async function startStream(prmpt) {
   const response = await fetch("https://artificialcoding.in/api/generate", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
 "model": "llama3.2:3b",
  "prompt": prmpt,
  "stream": true
})
      });

      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      while (true) {
        const { value, done } = await reader.read();
        if (done) break;

        const chunk = decoder.decode(value);
        const lines = chunk.split("\n").filter(Boolean);

        for (const line of lines) {
          const json = JSON.parse(line);
          if (json.response) {
           // output.textContent += json.response;
            addMessage(json.response);
          }
        }
      }
}
