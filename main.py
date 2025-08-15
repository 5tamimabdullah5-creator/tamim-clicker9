from flask import Flask, Response

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>Tamim Clicker</title>
<style>
    body { font-family: Arial; text-align: center; margin-top: 50px; background: #f4f4f4; }
    #circle { width: 100px; height: 100px; background: red; border-radius: 50%; margin: auto; cursor: pointer; transition: all 0.2s ease; }
    #counter { font-size: 24px; margin-top: 20px; }
    #reset { margin-top: 20px; padding: 10px 20px; font-size: 16px; cursor: pointer; }
    footer { margin-top: 40px; font-size: 14px; color: #555; }
</style>
</head>
<body>
    <div id="circle"></div>
    <div id="counter">Clicks: 0</div>
    <button id="reset">Reset</button>
    <footer>Made by Tamim Alfryh</footer>
<script>
    let count = 0;
    let size = 100;
    const circle = document.getElementById("circle");
    const counter = document.getElementById("counter");
    const resetBtn = document.getElementById("reset");
    circle.addEventListener("click", () => {
        count++;
        size += 10;
        circle.style.width = size + "px";
        circle.style.height = size + "px";
        counter.textContent = "Clicks: " + count;
    });
    resetBtn.addEventListener("click", () => {
        count = 0;
        size = 100;
        circle.style.width = size + "px";
        circle.style.height = size + "px";
        counter.textContent = "Clicks: 0";
    });
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return Response(HTML_PAGE, mimetype="text/html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
