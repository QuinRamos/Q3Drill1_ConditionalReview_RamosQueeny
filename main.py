from pyscript import document

def find_average(event):

    # values from HTML
    score1 = document.getElementById("score1").value
    score2 = document.getElementById("score2").value

    # convert into integers
    s1 = int(score1) if score1 else 0
    s2 = int(score2) if score2 else 0

    # calculate average
    avg = (s1 + s2) / 2

    # pass or fail
    if avg >= 75:
        result = f"Average: {avg:.2f} ✅ Passed"
    else:
        result = f"Average: {avg:.2f} ❌ Failed"

    # result
    document.getElementById("result").innerHTML = result
