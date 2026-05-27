from flask import Flask, render_template
import time

app = Flask(__name__, template_folder='../templates')

def function1(txt, pat, m, n):

    for i in range(m - n + 1):

        if txt[i:n+i] == pat:
            return i

    return -1

@app.route('/')

def home():

    f = open("input1.txt", "r")
    f2 = open("pattern.txt", "r")

    txt = f.read().strip()
    pat = f2.read().strip()

    stime = time.time()

    result = function1(txt, pat, len(txt), len(pat))

    etime = time.time()

    execution_time = etime - stime

    return render_template(
        "index.html",
        text=txt,
        pattern=pat,
        result=result,
        txtlen=len(txt),
        patlen=len(pat),
        exetime=execution_time
    )

if __name__ == "__main__":
    app.run(debug=True)