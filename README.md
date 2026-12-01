# r3 package

This is a package called r3. You can use
[Github-flavored Markdown](https://guides.github.com/features/mastering-markdown/)
to write your content.

## Release 0.1.0

Pull the image and run the integer increment command:

```bash
docker pull st112024801/r3:0.1.0
docker run --rm st112024801/r3:0.1.0 --addone 5
```

Expected standard output:

```text
6
```

Zero and negative integers are supported (`0` produces `1`, and `-1`
produces `0`). Non-integer CLI arguments are rejected with exit code 2.

Display the available options or package version:

```bash
docker run --rm st112024801/r3:0.1.0 --help
docker run --rm st112024801/r3:0.1.0 --version
```

The original greeting command is also available:

```bash
docker run --rm st112024801/r3:0.1.0 --message hi
```

Its standard output is `Hello world!: hi`; diagnostic logs are written to stderr.

## Development checks

```bash
make install-dev
make test-all
```

## Automatic Docker Hub publishing

After a PR is merged into `main`, GitHub Actions runs the unit/integration
and formatting/linting jobs. When both succeed, `push-latest` builds and
pushes `st112024801/r3:latest` for `linux/amd64` and `linux/arm64`.
Direct pushes to `main` follow the same checks. Feature branches and Git
tags run the checks but skip publishing; failed checks prevent publishing.

Repository Actions secrets required:

- `DOCKERHUB_USERNAME`: `st112024801`
- `DOCKERHUB_TOKEN`: a Docker Hub personal access token with Read & Write access

Store the token in GitHub repository settings, never in source files.
The workflow updates only `latest`; the `0.1.0` release tag stays unchanged.

```bash
docker pull st112024801/r3:latest
docker run --rm st112024801/r3:latest --addone 5
```

Expected output: `6`.
