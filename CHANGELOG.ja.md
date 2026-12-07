# 変更履歴

[English](CHANGELOG.md)

Japan Phone の主な変更をここに記録します。Java・Node.js・Python のパッケージは、同じ版番号でそろえて公開します。

書式は [Keep a Changelog](https://keepachangelog.com/ja/1.1.0/) に、版番号は [セマンティックバージョニング](https://semver.org/lang/ja/) に従います。

- **メジャー** — API の互換性を壊す変更と、総務省のデータ以外の理由で、受け付ける入力や結果の書き方を変えること。
- **マイナー** — 機能の追加と、同梱する総務省の番号データの更新。データの更新では、新しい基準日と変わった内容を明記します。
- **パッチ** — 同梱の番号データを変えない、コード・パッケージ・ドキュメントの不具合修正。

## [1.0.0] - 2026-12-07

最初の安定版です。コードと同梱データは 0.9.0 と同じで、0.9.0 を npm・PyPI・Maven Central から入れてテストしました。

### 変更

- Python のパッケージの分類を `Development Status :: 5 - Production/Stable` にしました。

## [0.9.0] - 2026-12-06

最初のリリースです。1.0.0 の前にテストするために公開しました。

### 追加

- Java 8 以上（`jp.kurashina:japan-phone`）、Node.js 22 以上とブラウザ（`@kurashina-design/japan-phone`）、Python 3.11 以上（`japan-phone`）のライブラリ。3言語で同じ API と同じ結果を提供します。
- `normalize`：日本でふつうに書かれる形（全角数字、漢数字、いろいろなハイフンや括弧、`+81`、`TEL:` などのラベル）の電話番号を1つ読み、国内表記・E.164 表記・種別を返します。崩れた入力を黙って直すことはしません。
- `isValid`（Python は `is_valid`）：番号計画と、総務省の固定電話の指定状況の表に照らして判定します。
- `extract`：文章から電話番号を、書かれた順に拾います。
- 総務省のページが示す令和8年（2026年）11月1日時点の指定状況による番号データ。各パッケージに同梱し、オフラインで動作し、実行時の外部依存はありません。`sources.json` に、出典のファイルごとの URL・SHA-256・日付を記録しています。
- 英語と日本語のドキュメントと使用例を載せたウェブサイト（<https://japan-phone.kurashina.jp/>）。

[1.0.0]: https://github.com/kurashina-design/japan-phone/releases/tag/v1.0.0
[0.9.0]: https://github.com/kurashina-design/japan-phone/releases/tag/v0.9.0
