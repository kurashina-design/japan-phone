# moshimoshi

[English](README.md)

日本の電話番号を、もっとシンプルに。Kurashina Design による Java・Node.js・Python 向けのオフライン正規化ライブラリです。

## 対応環境

Java 8 以上、Node.js 22 以上、Python 3.11 以上。2026年12月時点でセキュリティ更新が継続している最古の系統を採用しています。Java は Oracle の延長サポートを含みます。 [Oracle](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) · [Node.js](https://github.com/nodejs/Release#release-schedule) · [Python](https://devguide.python.org/versions/)

## 使い方

Node.js（ESM）

```js
import { normalize, isValid } from "@kurashina-design/moshimoshi";

normalize("〇九〇－一二三四－五六七八");
// { national: "090-1234-5678", digits: "09012345678",
//   international: "+819012345678", type: "mobile" }
isValid("090-ABCD-5678"); // false
```

Python

```python
from moshimoshi import is_valid, normalize

number = normalize("〇九〇－一二三四－五六七八")
if number is not None:
    print(number.national)
```

Java（Maven 座標 `jp.kurashina:moshimoshi:0.1.0`）

```java
import jp.kurashina.moshimoshi.PhoneNumbers;

PhoneNumbers.normalize("〇九〇－一二三四－五六七八")
    .ifPresent(number -> System.out.println(number.getNational()));
```

## 判定と整形

- 固定電話、音声携帯（060・070・080・090）、050、着信課金（0120・0800）、統一番号（0570）を扱います。固定電話は、総務省の表で確認できる先頭6桁を市外局番と市内局番に区切ります。「未使用」の帯も表に含まれていれば受理します。
- `international` は固定電話、音声携帯、050で `+81` 形式を返します。この3種別は `+81` 入力にも対応します。0120・0800・0570の国際出力は空です。国内表示は0120・0570が4-3-3、0800が4-3-4です。
- 半角・全角数字、1桁ずつの漢数字 `〇一二三四五六七八九`、半角・全角スペースと括弧・ハイフンに対応します。`‐`・`‑`・`−` もハイフンとして扱います。
- 局番や番号全体を囲む括弧を扱います。固定電話の区切りは番号表から決めるため、`0922（12）1234` も `092-212-1234` に揃えます。国際表記の `+81-(0)50-3818-1250` は、括弧付きの国内用 `0` を除いて処理します。
- 先頭の `TEL:`・`FAX:`・`電話:`・`電話番号:` と、末尾の `（代表）`・`（代）`・`（直通）` または明示的な `内線` 表記を扱います。結果には本番号だけが入り、内線番号は保持しません。
- 局番が省略された番号、複数番号を含む文字列、混入した英字、改行、括弧のない `+810…`、`零` や `十` を含む表記、020系・緊急通報などの短番号は対象外です。
- 不正・対象外の入力に `normalize` は `null`、`None`、または `Optional.empty()` を返します。妥当性は対応範囲における番号形式・番号帯の判定です。契約、通話、SMS到達の確認にはサービス側で別途確認が必要です。実行時依存やネット接続は不要です。

## ビルドとデータ更新

```sh
python3 tests/check.py
mvn -f java/pom.xml package
npm pack ./nodejs
python3 -m pip wheel --no-deps ./python
```

総務省の固定電話9表を加工し、市外局番の長さが同じ連続する接頭辞をまとめています。携帯・050・サービス番号の規則は、番号計画から [共通ルール](data/number-plan.json) に記録しています。資料別の基準日・URL・SHA-256は [出典メタデータ](data/sources.json)、利用条件は [NOTICE](NOTICE) を参照してください。

開発時には `python3 -m pip install -r scripts/requirements.txt` の後、`python3 scripts/update-data.py` で原本を取得し、3言語の同梱データを再生成できます。GitHub Actionsは週次と手動で更新を確認し、共通テストが通ればレビュー用PRを作ります。番号計画PDFが変わった場合は更新を停止するので、告示を確認して `data/number-plan.json` を更新します。自動PRにはリポジトリで GitHub Actions にPR作成を許可する設定が必要です。
