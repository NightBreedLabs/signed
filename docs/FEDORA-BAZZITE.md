# Install Signed on Fedora or Bazzite

## Fedora RPM

- If you already have a Signed RPM built for your Fedora release and architecture, skip to the install step. To build it, run these commands from the repository root. The [spec](../packaging/fedora/signed.spec) pins the upstream source snapshot. `spectool` downloads it and `rpmbuild` runs the Qt and CLI tests offscreen.

  ```bash
  sudo dnf install rpm-build rpmdevtools dnf5-plugins
  rpmdev-setuptree
  sudo dnf builddep packaging/fedora/signed.spec
  spectool -g -R packaging/fedora/signed.spec
  rpmbuild -bb packaging/fedora/signed.spec
  ```

- Use the path printed by `rpmbuild` for the main `signed` RPM, typically under `~/rpmbuild/RPMS/<arch>/`. Install it with DNF so it can resolve the runtime dependencies.

  ```bash
  sudo dnf install /path/to/signed.rpm
  signed --version
  signed open
  ```

- Launch **Signed** from the desktop menu and try **Open**. The file picker uses `xdg-desktop-portal` and the backend for your desktop session. Remove the package with `sudo dnf remove signed`.

## Bazzite with Distrobox

- On the Bazzite host, create a Fedora box. The example uses Fedora 45. Match the image tag and architecture to the RPM if you're using a prebuilt package.

  ```bash
  distrobox create --name signed-fedora --image registry.fedoraproject.org/fedora:45
  distrobox enter signed-fedora
  ```

- Inside the box, follow the Fedora RPM steps above using a checkout or RPM in your shared home directory. Export the desktop entry and optionally export a command to `~/.local/bin`.

  ```bash
  distrobox-export --app signed
  mkdir -p "$HOME/.local/bin"
  distrobox-export --bin /usr/bin/signed --export-path "$HOME/.local/bin"
  ```

- On the host, launch the exported **Signed** entry, or run `~/.local/bin/signed --version` if you exported the command. Open a PDF in your shared home to check GUI and file picker access. The app runs in the container and uses your desktop session's portal. See the [Bazzite Distrobox guide](https://docs.bazzite.gg/Installing_and_Managing_Software/Distrobox/).
- To uninstall, run `distrobox-export --delete --app signed` inside the box. If you exported the command, also run `distrobox-export --delete --bin /usr/bin/signed --export-path "$HOME/.local/bin"`. Then run `sudo dnf remove signed` inside the box.

## Bazzite user-local install

- Use this option if you want Signed to run directly on the Bazzite host and the host already has compatible Qt 6 (including Qt Quick and the platform plugin), Poppler Qt 6, qpdf, NSS tools, and Noto Sans. Build for the host's Fedora base and architecture. A copy of the executable still needs these dependencies at runtime. Use the Distrobox export above if any are missing.
- On the host, from the repository root, extract the executable from the matching RPM and use the existing desktop entry, icon and license. Use a different install path or remove the exported Distrobox command first if `~/.local/bin/signed` already points to it.

  ```bash
  rpm_file=/absolute/path/to/signed.rpm
  stage=$(mktemp -d)
  (cd "$stage" && rpm2cpio "$rpm_file" | cpio -id './usr/bin/signed')
  ldd "$stage/usr/bin/signed"
  "$stage/usr/bin/signed" --version
  ```

- If the dependency check reports no missing libraries and the version command succeeds, install the files under your home directory. The launcher uses an absolute executable path so it works regardless of the desktop session's `PATH`.

  ```bash
  data_home=${XDG_DATA_HOME:-"$HOME/.local/share"}
  install -Dm0755 "$stage/usr/bin/signed" "$HOME/.local/bin/signed"
  install -Dm0644 pkgbuild/signed.svg "$data_home/icons/hicolor/scalable/apps/signed.svg"
  install -Dm0644 LICENSE "$data_home/licenses/signed/LICENSE"
  mkdir -p "$data_home/applications"
  sed "s|^Exec=.*|Exec=\"$HOME/.local/bin/signed\" open %f|" \
      pkgbuild/signed.desktop > "$data_home/applications/signed.desktop"
  ```

- Start `~/.local/bin/signed open` or launch **Signed** from the desktop menu. Remove the four files installed above to uninstall.
