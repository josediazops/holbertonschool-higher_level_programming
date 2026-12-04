# Basics of HTTP/HTTPS

## 1. HTTP vs HTTPS

HTTP sends data as plain text, so anyone on the network path can read or change it. HTTPS is HTTP inside an encrypted TLS connection. It protects three things: privacy (eavesdroppers see gibberish), integrity (data can't be altered unnoticed), and authentication (a certificate proves the server is who it claims to be).

When I ran `curl -v https://jsonplaceholder.typicode.com`, the output showed a TLS handshake and `SSL certificate verify ok` before any HTTP data was sent. An `http://` request has none of that.

| | HTTP | HTTPS |
|---|---|---|
| Encryption | None | TLS |
| Default port | 80 | 443 |
| Server identity | Not verified | Verified by certificate |

## 2. Structure of a request and response

Request (lines starting with `>` in `curl -v`):

```
GET / HTTP/2
Host: jsonplaceholder.typicode.com
User-Agent: curl/8.5.0
Accept: */*
```

Response (lines starting with `<`):

```
HTTP/2 200
content-type: text/html; charset=UTF-8
server: cloudflare

<html>... body ...</html>
```

A request has a request line (method, path, version), headers, a blank line, and an optional body. A response has a status line (version, code), headers, a blank line, and a body.

## 3. HTTP methods

| Method | Description | Use case |
|---|---|---|
| GET | Retrieves data | Loading a page or fetching `/posts/1` |
| POST | Creates a resource | Submitting a form; `POST /posts` returned 201 |
| PUT | Replaces a resource entirely | Sending all fields of a post to `/posts/1` |
| PATCH | Partially updates a resource | Changing only the `title` of a post |
| DELETE | Removes a resource | `DELETE /posts/11` |

## 4. Status codes

| Code | Description | Scenario |
|---|---|---|
| 200 | OK | `GET /posts/1` returned the post |
| 201 | Created | `POST /posts` created a new post (id 101) |
| 301 | Moved Permanently | A site redirects `http://` to `https://` |
| 404 | Not Found | `GET /post/1` (typo) found nothing |
| 500 | Internal Server Error | The server code crashes while handling a request |

Codes are grouped by first digit: 1xx informational, 2xx success, 3xx redirection, 4xx client error, 5xx server error.