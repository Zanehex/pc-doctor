
# takes the number given and then returns a str of its respected status; is assumed it will be used for numbers out of 100 and that the higher the number the worse it is.

def check_status(variable, ok=50, warning=80, critical =100):
    if variable <= ok:
        status = "ok"
    elif variable <= warning:
        status = "warning"
    elif variable <= critical:
        status = "critical"
    elif variable > critical:
        status = f"status is beyond critical, and at {variable}"
    else:
        status = "ERROR"
    return status

