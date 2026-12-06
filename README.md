# password-policy-verifier
# Password Policy & Access Rule Verifier (COMP 20074 - SQA)

This repository contains the core verification function (`verify_password_policy`) and Software Quality Assurance (SQA) tracking artifacts for the **Password Policy & Access Rule Verifier** project.

## Overview
- **Business Requirement BR-01:** Enforces password policy rules and blocks reuse of previous passwords.
- **Business Requirement BR-02:** Locks accounts after 5 consecutive failed login attempts and supports timely verification responses.
- **Control Flow Complexity:** Cyclomatic Complexity $V(G) = 5$ with 5 basis paths across nodes `N1`–`N10`.

## Files
- `verify_password_policy.py`: Python implementation of the password and access policy verification logic.
