from http.server import BaseHTTPRequestHandler, HTTPServer
content='''

<!DOCTYPE html>
<html>
<head>
    <title>Laptop Configuration</title>
    <style>
        body {
            font-family: Arial;
            background-color: #eef2f7;
            text-align: center;
        }

        h1 {
            color: darkblue;
        }

        table {
            margin: auto;
            border-collapse: collapse;
            width: 60%;
            background-color: white;
        }

        th, td {
            border: 1px solid black;
            padding: 12px;
        }

        th {
            background-color: lightblue;
        }
    </style>
</head>

<body>

    <h1>Laptop Configuration Details</h1>

    <h3>Name:K C Sharath</h3>
    <h3>Register Number: 26010717</h3>

    <table>
        <tr>
            <th>Component</th>
            <th>Configuration</th>
        </tr>

        <tr>
            <td>Processor</td>
            <td>Intel Core 5 210H</td>
        </tr>

        <tr>
            <td>RAM</td>
            <td>16 GB</td>
        </tr>

        <tr>
            <td>Graphics</td>
            <td>Intel UHD Graphics</td>
        </tr>

        <tr>
            <td>Operating System</td>
            <td>Windows 11</td>
        </tr>

        <tr>
            <td>Architecture</td>
            <td>64-bit</td>
        </tr>

    </table>

</body>
</html>

'''
class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        print("Get request received")
        self.send_response(200)
        self.send_header('content-type','text/html')
        self.end_headers()
        self.wfile.write(content.encode())
print("My webserver is running!")
server_address=('',8000)
httpd=HTTPServer(server_address,MyServer)
httpd.serve_forever()
