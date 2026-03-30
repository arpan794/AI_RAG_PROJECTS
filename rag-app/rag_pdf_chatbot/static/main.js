async function ask_question(){
    const questionInput = document.getElementById("question");
    const answerBox = document.getElementById("answer");

    const question = questionInput.value.trim();

    if (!question) {
        alert("Please enter a question");
    }

    answerBox.innerText = "Thinking...."

    const response = await fetch("/ask", {
        method: "POST",
        headers:{
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ question })
    });

    const data = await response.json()

    answerBox.innerText = data.answer || "No answer found"

}