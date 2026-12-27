<p><picture><source media="(max-width: 767px)" srcset="assets/header-narrow.svg"><img src="assets/header.svg" alt="Tim Bierbaum, backend and mobile developer from Germany. Rust, Delphi, Flutter, Dart, C#."></picture></p>

<p><a href="https://linkedin.com/in/tim-bierbaum"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/linkedin-dark.svg"><img src="assets/linkedin-light.svg" width="190" alt="Connect on LinkedIn"></picture></a></p>

### Projects

<p>
<picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="assets/oraci-narrow-dark.svg"><source media="(max-width: 1199px)" srcset="assets/oraci-narrow-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/oraci-dark.svg"><img src="assets/oraci-light.svg" alt="Oraci: static analysis for Delphi, public soon"></picture>
<a href="https://github.com/bierbaumtim/keel"><picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="assets/keel-narrow-dark.svg"><source media="(max-width: 1199px)" srcset="assets/keel-narrow-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/keel-dark.svg"><img src="assets/keel-light.svg" alt="keel: desktop app for many Git repositories"></picture></a>
<picture><source media="(max-width: 1199px) and (prefers-color-scheme: dark)" srcset="assets/lodiq-narrow-dark.svg"><source media="(max-width: 1199px)" srcset="assets/lodiq-narrow-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/lodiq-dark.svg"><img src="assets/lodiq-light.svg" alt="Lodiq: SQL Server and Postgres client, public soon"></picture>
</p>
<p>
<a href="https://github.com/bierbaumtim/yalp"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/yalp-dark.svg"><img src="assets/yalp-light.svg" width="412" alt="yalp: logging package for Dart"></picture></a>
<a href="https://github.com/bierbaumtim/xsd-delphi-code-gen"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/xsd-dark.svg"><img src="assets/xsd-light.svg" width="412" alt="xsd-delphi-code-gen: Delphi code from XSD files"></picture></a>
</p>

### Open source contributions

<p>
<a href="https://github.com/ABausG/home_widget/pulls?q=is%3Apr+is%3Amerged+author%3Abierbaumtim"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/home-widget-dark.svg"><img src="assets/home-widget-light.svg" width="412" alt="home_widget: iOS Uint8List support"></picture></a>
<a href="https://github.com/juliansteenbakker/flutter_secure_storage/pulls?q=is%3Apr+is%3Amerged+author%3Abierbaumtim"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/secure-storage-dark.svg"><img src="assets/secure-storage-light.svg" width="412" alt="flutter_secure_storage: Keychain fixes"></picture></a>
</p>


### Latest releases
{{ range recentReleases 3 }}
- [{{ .Name }}]({{ .URL }}) [`{{ .LastRelease.TagName }}`]({{ .LastRelease.URL }})
{{- end }}
