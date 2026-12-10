---
title: Nature Remo
---

# Nature Remo (custom.nature-remo)

## 目的

Nature Remo 配下のデバイスと家電について、センサーの状態確認と赤外線による操作を、チャットから行えるようにするため。

## 起動条件

- Nature Remo のデバイスと家電を読むとき
- センサーのイベントを確認するとき
- 家電を操作するとき (信号送信、エアコンのオン・オフ)

## 内容

- 接続先は Nature Remo Cloud API (api.nature.global)。キーは Nature のアカウントで発行し、Muse の安全な登録フローで登録する。認証は Bearer
- ヘルパーは bin/remo.py。読み取りは appliances (家電の一覧と設定)、devices (デバイスとオンライン状態、最新のセンサーイベント)、me (アカウント)。操作は send-signal (信号 ID の送信)、aircon-on と aircon-off (現在設定を保ったままのオンと、電源オフボタンでのオフ)
- 赤外線家電は実際のオン・オフ状態を持たない。照明のように信号名が同じ名前で重なる場合は、名前ではなく信号の順序と画像フィールド (ico_on、ico_off) で対応を読み、持ち主の確認で確定する
- 信号送信の成功は API が受け付けたという意味で、物理的に切り替わった保証にはならない

## 参照

- Nature Developer Page (Cloud API の仕様とトークンの発行): https://developer.nature.global/
