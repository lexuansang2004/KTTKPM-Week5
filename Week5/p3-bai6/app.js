const express = require("express");
const app = express();

app.get("/", (req, res) => {
  res.send("Hello CI/CD");
});

app.listen(3006, () => console.log("Running"));