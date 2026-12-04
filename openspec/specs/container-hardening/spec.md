# container-hardening Specification

## Purpose

Defines the container image's baseline security posture: the application runs as a non-root user, and the image is produced by a multi-stage build that keeps build-time tooling out of the runtime.

## Requirements

### Requirement: Non-root execution
The container image MUST run the application process as a non-root user (effective UID not 0).

#### Scenario: Process runs as non-root
- **WHEN** the container is started
- **THEN** the application process runs with an effective user ID that is not 0

### Requirement: Multi-stage image build
The container image MUST be produced by a multi-stage build so that build-time dependencies and intermediate layers are excluded from the final runtime stage.

#### Scenario: Runtime image excludes build tooling
- **WHEN** the image is built
- **THEN** the final runtime stage does not contain the compiler and packaging tooling used in the builder stage

#### Scenario: Runtime image still serves the API
- **WHEN** the built image is run
- **THEN** the API is served on port 8080 as before
