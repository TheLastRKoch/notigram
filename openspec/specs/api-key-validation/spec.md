# api-key-validation Specification

## Purpose

Ensures the shared secret protecting the `/send` endpoint cannot be left as a trivially guessable or placeholder value, by failing fast at startup when the configured API key is missing or too weak.

## Requirements

### Requirement: Reject missing API key
The service MUST fail to start when `API_KEY` is unset or empty.

#### Scenario: Missing API key
- **WHEN** the service starts with `API_KEY` unset or empty
- **THEN** it exits with an error and does not begin serving requests

### Requirement: Reject placeholder API key
The service MUST fail to start when `API_KEY` equals a known placeholder such as `change-me`.

#### Scenario: Placeholder API key
- **WHEN** `API_KEY` equals a known placeholder such as `change-me`
- **THEN** the service exits with an error identifying the rejected value

### Requirement: Reject short API key
The service MUST fail to start when `API_KEY` is fewer than 16 characters.

#### Scenario: Short API key
- **WHEN** `API_KEY` is fewer than 16 characters
- **THEN** the service exits with an error stating the minimum length

### Requirement: Accept strong API key
The service SHALL start normally when `API_KEY` is at least 16 characters and not a known placeholder.

#### Scenario: Strong API key
- **WHEN** `API_KEY` is at least 16 characters and not a placeholder
- **THEN** the service starts and protects `/send` with that key
