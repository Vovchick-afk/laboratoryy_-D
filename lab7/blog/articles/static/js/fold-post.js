var foldBtns = document.getElementsByClassName("fold-button");

for (var i = 0; i < foldBtns.length; i++) {
    foldBtns[i].addEventListener("click", function(event) {
        var postElement = event.target.parentElement;
        while (postElement && !postElement.classList.contains("one-post")) {
            postElement = postElement.parentElement;
        }
        if (!postElement) {
            return;
        }
        postElement.classList.toggle("folded");
        if (postElement.classList.contains("folded")) {
            event.target.innerHTML = "развернуть";
        } else {
            event.target.innerHTML = "свернуть";
        }
    });
}