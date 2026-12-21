---
title: vue の補足
genre: programming
---

[vue](../vue/) の書きかけの部分を補う記事である。元の記事は書いたときのまま残している。元の記事は本の章立てを写したもので、多くの見出しが空になっている。空の見出しの中身を、今の Vue.js に合わせて補う。

## 元の記事のころの Vue と今の Vue

元の記事のコードは Vue 2.5 (`vue@2.5.17`) のものである。Vue 2 は2023年12月31日にサポートが終わり、今の版は Vue 3 である。元の記事に出てくる道具は、次のように置き換わっている。

| 元の記事 | 今 |
| --- | --- |
| `new Vue({ el: "#app" })` | `createApp({}).mount("#app")` |
| Vuex | Pinia (公式の状態管理。Vuex は保守だけになった) |
| Vue CLI (webpack) | `npm create vue@latest` (create-vue、Vite を使う) |
| Options API だけ | Options API と Composition API (`setup` と `ref`) |

```js
import { createApp, ref } from "vue";

createApp({
  setup() {
    const count = ref(0);
    return { count };
  },
  template: `<button @click="count++">{{ count }}</button>`,
}).mount("#app");
```

## VI 歴史と類型 (1.1 から 1.4)

- 1.1 現代の Web フロントエンド開発の複雑化: 画面の中で状態が変わるアプリ (SPA) が増え、DOM を手で書き換えるやり方では、どの状態がどの表示に対応するか追えなくなった。
- 1.2 Vue.js の特徴: データを変えると表示が自動で変わる (リアクティブ)、HTML に近いテンプレート、コンポーネント単位で画面を組む。
- 1.3 Vue.js の設計思想: 小さく始めて、必要になったら機能を足せる。
- 1.4 プログレッシブフレームワーク: 1枚のページに `<script>` で入れるだけの使い方から、ルーティング、状態管理、ビルドを持つ大きなアプリまで、段階的に使う範囲を広げられる。

## III 設計 (2.6 から 2.10)

### 2.6 テンプレート構文

- `{{ 式 }}`: 値を文字として出す
- `v-bind:属性` (省略して `:属性`): 属性に値を入れる
- `v-on:イベント` (省略して `@イベント`): イベントで処理を呼ぶ

### 2.9 ディレクティブ

| ディレクティブ | 働き |
| --- | --- |
| `v-if` と `v-else` | 条件で要素を出したり消したりする |
| `v-show` | CSS の `display` で見せたり隠したりする |
| `v-for` | 配列の数だけ要素を繰り返す。`:key` を付ける |
| `v-model` | 入力欄とデータを双方向につなぐ |
| `v-bind` と `v-on` | 上のテンプレート構文のとおり |

### 2.10 ライフサイクル

インスタンスは作られる、画面に付く (マウント)、更新される、外される、の順に進み、それぞれの時点で処理を差し込める。

| 時点 | Options API | Composition API |
| --- | --- | --- |
| 作られた後 | `created` | `setup` の中にそのまま書く |
| マウントの後 | `mounted` | `onMounted` |
| 更新の後 | `updated` | `onUpdated` |
| 外される前 | `beforeUnmount` (Vue 2 では `beforeDestroy`) | `onBeforeUnmount` |

## 3 Component

- 3.2 Definition: コンポーネントは、テンプレートとデータと処理をまとめた部品である。今はふつう `.vue` ファイル (SFC) 1つに1つ書く。
- 3.3 コンポーネント間の連携: 親から子へは props で値を渡し、子から親へは `emit` でイベントを送る。離れたコンポーネントの間では provide と inject、または Pinia を使う。

```vue
<!-- 子: Counter.vue -->
<script setup>
const props = defineProps({ start: Number });
const emit = defineEmits(["done"]);
</script>
<template>
  <button @click="emit('done')">{{ props.start }}</button>
</template>
```

- 3.4 Design: 1つのコンポーネントに1つの役目を持たせ、データを変える場所を親か Pinia の1か所に決める。

## 4 Vue Router

Vue Router は、URL と表示するコンポーネントを対応づける公式のライブラリである。

```js
import { createRouter, createWebHistory } from "vue-router";

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/", component: Home },
    { path: "/tasks/:id", component: TaskDetail }, // :id は URL の一部を受け取る
  ],
});
```

- `<RouterLink to="/">` でページを移り、`<RouterView />` の場所に今のページが出る。
- `router.beforeEach` (ナビゲーションガード) で、ログインしていなければログイン画面へ回す、といった処理を書く。

## 5 高度な機能

元の記事の animation は、`<Transition>` と `<TransitionGroup>` で、要素が出入りするときに CSS のクラスを付けて動かす。ほかに、再利用する処理をまとめる composable (Vue 2 のミックスインにあたる)、独自のディレクティブ、プラグインがある。

## 6 SFC (Single File Components)

- 6.3 仕様: `.vue` ファイルは `<template>`、`<script>` (今は `<script setup>`)、`<style>` の3つの区画でできている。`<style scoped>` にすると、そのコンポーネントの中だけに CSS が当たる。
- 6.4 Build: `.vue` はブラウザでそのまま動かないので、ビルドで JavaScript に変える。今は Vite と `@vitejs/plugin-vue` が行う (元の記事の Vue Loader は webpack 用)。

## II Setup (8.3 から 8.8)

```sh
npm create vue@latest
cd <プロジェクト名>
npm install
npm run dev
```

作るときに、TypeScript、Vue Router、Pinia、Vitest (単体テスト)、Playwright か Cypress (E2E テスト)、ESLint を入れるかを聞かれる。元の記事の 8.4 VueCLI、8.5 Build、8.6 Test Env はこの1つのコマンドにまとまった。

## IV Design と V Implementation (9 と 10)

- 9.1 の Atoms、Molecules、Organisms、templates は Atomic Design の分け方である。ボタンのような最小の部品から、それを組み合わせた部品、画面の区画、ページの骨組みへと大きくしていく。
- 9.3 状態の設計: 画面をまたいで使う状態 (ログイン中の利用者、ボードとタスクの一覧) だけを Pinia の store に置き、1画面だけの状態はコンポーネントに置く。
- 10.6 E2E Test: Playwright か Cypress で、実際のブラウザを動かしてログインからタスクの作成までを試す。
- 10.8 Build & Deploy: `npm run build` で `dist/` に静的なファイルができる。これを静的ホスティングに置く。

## 出典

- [Vue.js 公式: クイックスタート](https://ja.vuejs.org/guide/quick-start)
- [Vue.js 公式: Vue 2 のサポート終了](https://v2.vuejs.org/lts/)
- [Vue.js 公式: テンプレート構文](https://ja.vuejs.org/guide/essentials/template-syntax)
- [Vue.js 公式: ライフサイクルフック](https://ja.vuejs.org/guide/essentials/lifecycle)
- [Vue.js 公式: コンポーネントの基礎](https://ja.vuejs.org/guide/essentials/component-basics)
- [Vue.js 公式: 状態管理](https://ja.vuejs.org/guide/scaling-up/state-management)
- [Vue.js 公式: 単一ファイルコンポーネント](https://ja.vuejs.org/guide/scaling-up/sfc)
- [Vuex 公式: What is Vuex?](https://vuex.vuejs.org/)
- [Vue Router 公式](https://router.vuejs.org/ja/)
- [Atomic Design (Brad Frost)](https://atomicdesign.bradfrost.com/chapter-2/)
