import { render, screen, fireEvent } from "@testing-library/react";
import Login from "../src/Login";
import { test, expect } from "vitest";

test("renders login page", () => {
  render(<Login />);
  expect(screen.getByText("Login Page")).toBeTruthy();
});

test("button click works", () => {
  render(<Login />);
  fireEvent.click(screen.getByText("Login"));
  expect(screen.getByText("Login Successful")).toBeTruthy();
});