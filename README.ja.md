# japan-phone

[English](README.md) · [Web サイト](https://japan-phone.kurashina.jp/ja/)

日本の電話番号を、もっとシンプルに。総務省の番号計画と指定状況の表に基づいて、日本の電話番号を判定・整形するライブラリです。Java・Node.js・Python 向けで、オフラインで動きます。Kurashina Design が開発しています。

## 特長

- **総務省の資料にない番号を通しません。** 判定の根拠は、総務省の番号計画と、固定電話の市内局番の指定状況の表だけです。たとえば `03-1234-5678` は、指定状況の表に `03-1234` の番号帯がないので不正と判定します。
- **日本語で書かれた番号を、そのまま取り込めます。** Web ページや名刺からコピーした `電話番号：03-5253-8111（内線２１‐２１４）` は、`03-5253-8111` になります。`〇九〇－一二三四－五六七八` は、`090-1234-5678` になります。文章の中から番号を拾う `extract` もあります。
- **崩れた入力を黙って直しません。** `normalize` は、`090--1234-5678` や `090-ABCD-5678` を推測で直さず、不正と判定します。入力欄で、誤りを利用者に知らせる用途に向いています。
- **判定の根拠を追えます。** 同梱データは、総務省の資料を手で書き写さず、プログラムで変換して作ります。使った資料の URL、SHA-256、基準日を [出典メタデータ](data/sources.json) に記録しているので、どの資料のどの版に基づく判定かを確かめられます。総務省の資料の更新は毎週確認します。

## 対応環境

Java 8 以上、Node.js 22 以上、Python 3.11 以上。npm パッケージは、Vite や webpack などのバンドラーを通して、ブラウザでもそのまま動きます。2026年12月時点でセキュリティ更新が継続している最古の系統を採用しています。Java は Oracle の延長サポートを含みます。 [Oracle](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) · [Node.js](https://github.com/nodejs/Release#release-schedule) · [Python](https://devguide.python.org/versions/)

## 使い方

Node.js（ESM）

```js
import { normalize, isValid, extract } from "@kurashina-design/japan-phone";

normalize("〇九〇－一二三四－五六七八");
// { national: "090-1234-5678", digits: "09012345678",
//   international: "+819012345678", type: "mobile" }
isValid("090-ABCD-5678"); // false

extract("本社 03-5253-8111／携帯 〇九〇－一二三四－五六七八まで");
// [ { national: "03-5253-8111", ... }, { national: "090-1234-5678", ... } ]
```

npm パッケージは、フレームワークに依存しない普通の関数です。Vue や React などでは、Vue の `computed` のように、入力から値を計算する場所で `normalize` を呼びます。番号表は JavaScript のモジュールとして入っていて、圧縮後（gzip）で約 14 KB です。

Python

```python
from japan_phone import extract, is_valid, normalize

number = normalize("〇九〇－一二三四－五六七八")
if number is not None:
    print(number.national)

for number in extract("お問い合わせは090-1234-5678まで"):
    print(number.national)
```

Java（Maven 座標 `jp.kurashina:japan-phone:1.0.0`）

```java
import jp.kurashina.japanphone.JapanPhoneNumber;
import jp.kurashina.japanphone.JapanPhone;

JapanPhone.normalize("〇九〇－一二三四－五六七八")
    .ifPresent(number -> System.out.println(number.getNational()));

for (JapanPhoneNumber number : JapanPhone.extract("お問い合わせは090-1234-5678まで")) {
    System.out.println(number.getNational());
}
```

Java の `getType()` は enum の `JapanPhoneType` を返します。`toString()` は、ほかの言語と同じ `fixed_line` などの文字列です。

## libphonenumber との使い分け

Google の [libphonenumber](https://github.com/google/libphonenumber) は、世界各国の番号を扱う、広く使われているライブラリです。日本の番号の区切り方は、japan-phone と同じ結果になります。違いは、妥当と判定する範囲と、日本語の入力の扱いです。

| 入力 | japan-phone | libphonenumber |
|---|---|---|
| `03-1234-5678` | 不正 | 妥当 |
| `090--1234-5678` | 不正 | 妥当 |
| `090-ABCD-5678` | 不正 | Java 版は `090-2223-5678` に変換、JavaScript 版は解析不能 |
| `〇九〇－一二三四－五六七八` | `090-1234-5678` | 解析不能 |
| `電話番号：03-5253-8111（内線２１‐２１４）` | `03-5253-8111` | 解析不能 |

libphonenumber は、Java 版 9.0.45 と libphonenumber-js 1.13.18 で、2026年12月に確かめました。地域を `JP` として解析し、`isValidNumber` で判定しています。

文章から番号を拾う機能は、libphonenumber にもあります（`findNumbers`）。試した例の多くで、`extract` と同じ番号を拾いました。主な違いは2つです。`extract` は漢数字で書かれた番号も拾います。また、番号計画や総務省の表に合わない番号（`03-1234-5678`、`092-123-4567` など）は拾いません。このほか、同じ番号が続けて書かれたときや、区切りを間違えた番号など、どこまでを1つの番号とみなすかも、入力や `findNumbers` の設定によって異なります。

- 日本の番号を厳しく判定したい場合は japan-phone が、海外の番号も扱う場合は libphonenumber が向いています。
- 両方を使う場合は、`international` の値（`+81…` の E.164 形式）で受け渡せます。
- japan-phone は対応範囲を絞っています。020（データ伝送携帯）、0990、短い番号、海外の番号は扱いません。

## 判定と整形

- 固定電話、音声携帯（060・070・080・090）、050、着信課金（0120・0800）、統一番号（0570）を扱います。固定電話は、総務省の表で確認できる先頭6桁を市外局番と市内局番に区切ります。「未使用」の帯も表に含まれていれば受理します。
- `international` は固定電話、音声携帯、050で `+81` 形式を返します。この3種別は `+81` 入力にも対応します。0120・0800・0570の国際出力は空です。国内表示は0120・0570が4-3-3、0800が4-3-4です。
- 半角・全角数字、1桁ずつの漢数字 `〇一二三四五六七八九`、半角・全角スペースと括弧・ハイフンに対応します。`‐`・`‑`・`−` もハイフンとして扱います。
- 局番や番号全体を囲む括弧を扱います。固定電話の区切りは番号表から決めるため、`0922（12）1234` も `092-212-1234` に揃えます。国際表記の `+81-(0)50-3818-1250` は、括弧付きの国内用 `0` を除いて処理します。
- 先頭の `TEL:`・`FAX:`・`電話:`・`電話番号:` と、末尾の `（代表）`・`（代）`・`（直通）` または明示的な `内線` 表記を扱います。結果には本番号だけが入り、内線番号は保持しません。
- `normalize` に渡せるのは128文字までです。空白として扱うのは半角・全角スペースだけで、タブや改行を含む値は不正と判定します。
- `normalize` では、局番が省略された番号、複数番号を含む文字列、混入した英字、改行、括弧のない `+810…`、`零` や `十` を含む表記、020系・緊急通報などの短番号は対象外です。文章から番号を拾うには `extract` を使います。
- `extract` は、文字列の中から番号を探し、見つかった順に `normalize` と同じ形の結果の一覧を返します。見つからないときは空の一覧です。同じ番号が2回あれば2件返します。
  - 番号の前後には、どんな文字があってもかまいません。改行を含む長い文章も渡せます。
  - 数字のまとまりの間は、半角・全角スペース、ハイフン（`ー` などの長音記号やダッシュを含む）、括弧、`.` を3文字までつなげて1つの番号とみなします。
  - 番号の判定は `normalize` と同じく厳しく、番号計画や総務省の表に合わない数字の並びは拾いません。長い数字の並びの一部を番号として切り出すこともしません。アラビア文字の数字など、ほかの文字体系の数字（Unicode 18.0 の十進数字に固定）も、数字の並びの一部として扱います。
  - 区切りの位置は見ません。`0120-12-3456` や `0922-12-1234` のように区切りを間違えた番号も、正しい区切りで返します。そのため、部品番号のように電話番号と同じ桁の数字の並びが、たまたま妥当な番号帯に入ると拾います（例：`0352-538-111` → `03-5253-8111`）。
  - 国際表記は、`+81` で始まる固定電話、音声携帯、050の番号を拾います。`+81-0-90-1234-5678` のように、国内用の `0` を区切って書いたものも読みます。
  - `+1` や `+999` など、`+81` 以外で始まる数字の並びは、海外の番号とみなして、つながった数字ごと拾いません。`+` と数字の間に3文字までの区切りがあっても同じです。そのため、`基本料金 + 090-1234-5678` のように飾りの `+` の後にある番号も拾いません。そのため、`+1 090-1234-5678` から日本の番号を作ることはありません。
- 不正・対象外の入力に `normalize` は `null`、`None`、または `Optional.empty()` を返します。妥当性は対応範囲における番号形式・番号帯の判定です。契約、通話、SMS到達の確認にはサービス側で別途確認が必要です。実行時依存やネット接続は不要です。

## 基準日と出典

同梱データは、総務省のページで令和8年11月1日時点とされている指定状況に基づきます。各表のファイル内の日付は、その表に最後に変化があった日です。総務省は、更新のない表の日付を書き換えません。そのため、表によって日付が古く見えることがありますが、内容は令和8年11月1日時点で最新です。

## ビルドとデータ更新

```sh
python3 tests/check.py
python3 tests/crosscheck.py
python3 tests/check-as-of.py
python3 tests/check-version.py
mvn -f java/pom.xml package
npm pack ./nodejs
python3 -m pip wheel --no-deps ./python
```

`tests/check.py` は3言語で共通のテストを、`tests/crosscheck.py` は番号表の全規則の検査と、固定シードで生成した入力での3言語の結果の突き合わせを行います。`tests/check-as-of.py` は、README とサイトに書いた基準日や資料の一覧が、[出典メタデータ](data/sources.json) と一致するかを確かめます。`tests/check-version.py` は、3つのパッケージと README・サイトの版番号が同じかを確かめます。

版ごとの変更は [変更履歴](CHANGELOG.ja.md) にあります。PyPI（と試し公開用の TestPyPI）と、2回目以降の版の npm へは、[公開用のワークフロー](.github/workflows/release.yml)を `v1.0.0` のような版のタグから手動で実行し、承認の後に公開します。Maven Central と、npm の最初の版は手元から公開します（`mvn -P central-release clean deploy`、`npm publish --access public`）。

総務省の固定電話9表を加工し、市外局番の長さが同じ連続する接頭辞をまとめています。携帯・050・サービス番号の規則は、番号計画から [共通ルール](data/number-plan.json) に記録しています。資料別の基準日・URL・SHA-256は [出典メタデータ](data/sources.json)、利用条件は [NOTICE](NOTICE) を参照してください。

Web サイト（`site/`）は Nuxt で作っています。`cd site && npm ci && npm run dev` で http://localhost:4900 に開きます。使用例の3言語のコードは `site/snippets/` にあり、`python3 scripts/site_snippets.py check` で、3言語の出力が同じことと、ページが最新であることを確かめます。コードを直したら `python3 scripts/site_snippets.py write` でページを更新します。

開発時には `python3 -m pip install -r scripts/requirements.txt` の後、`python3 scripts/update-data.py` で原本を取得し、3言語の同梱データを再生成できます。GitHub Actionsは週次と手動で更新を確認し、共通テストが通ればレビュー用PRを作ります。README やサイトに古い基準日が残っていれば、直す箇所をPRの本文に書き出します。番号計画PDFが変わった場合は更新を停止するので、告示を確認して `data/number-plan.json` を更新します。自動PRにはリポジトリで GitHub Actions にPR作成を許可する設定が必要です。
