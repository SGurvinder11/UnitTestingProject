import { useState } from "react";

export default function Login() {
  const [msg, setMsg] = useState("");

  return (
    <div>
      <h1>Login Page</h1>
      <button onClick={() => setMsg("Login Successful")}>
        Login
      </button>
      <p>{msg}</p>
    </div>
  );
}