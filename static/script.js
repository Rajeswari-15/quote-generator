function getQuote() {

    fetch("/get_quote")
        .then(response => response.json())
        .then(data => {

            document.getElementById("quote").innerText =
                `"${data.quote}"`;

            document.getElementById("author").innerText =
                `- ${data.author}`;

            setTimeout(() => {
                location.reload();
            }, 1000);

        })
        .catch(error => {
            console.error(error);
            alert("Failed to fetch quote.");
        });
}