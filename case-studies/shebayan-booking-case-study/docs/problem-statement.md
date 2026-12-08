# Problem Statement · Booking & Reservation System

## Workflow constraint

Two visitors see an open slot and try to book it at the same time.

The key handoff is **guest → scheduler**. The system must preserve enough context after each transition for the next operator to validate what happened.

## Where failure matters

Double booking, midnight conversion, expired hold, payment settlement mismatch can affect authoritative records or operator trust. In a role play, ask users to perform a recovery scenario before approving the interaction design.

## Acceptance outcome

An operator can explain a confirmed booking and release its earlier hold without exposing guest information.
