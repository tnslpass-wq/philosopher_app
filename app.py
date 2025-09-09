import streamlit as st
import numpy as np
st.set_page_config(layout="wide", page_title="あなたの哲学者診断", page_icon="🧠")
# st.set_page_config(...) のすぐ下に追加
st.markdown("""
<style>
/* Google Fontsから読みやすいフォントをインポート */
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap');

/* 全体に新しいフォントを適用 */
html, body, [class*="st-"], div.stButton > button:first-child {
    font-family: 'Noto Sans JP', sans-serif;
}

/* ページ全体の背景 */
.main {
    background: url('https://www.transparenttextures.com/patterns/notebook-dark.png');
    background-color: #2e3440;
    color: white;
}

/* メインコンテンツエリアを透明に */
.main .block-container {
    background-color: rgba(0,0,0,0);
    box-shadow: none;
    border: none;
}

/* 質問文を対話ウィンドウ風に */
h3 {
    background-color: rgba(46, 52, 64, 0.8);
    border: 2px solid #d8dee9;
    border-radius: 15px;
    padding: 2rem;
    text-align: center;
    line-height: 1.7;
    color: #eceff4;
    box-shadow: 0 4px 12px rgba(0,0,0,0.5);
}

/* ボタンをゲームの選択肢風に */
div.stButton > button:first-child {
    border: 2px solid #88c0d0;
    border-radius: 10px;
    background-color: #4c566a;
    color: #eceff4;
    font-size: 16px;
    font-weight: 700;
    width: 100%;
    transition: all 0.2s ease;
    padding: 1rem;
    margin-top: 0.5rem;
}

/* ボタンホバー時 */
div.stButton > button:first-child:hover {
    border-color: #b48ead;
    background-color: #5e81ac;
    transform: scale(1.02);
}

/* h1（タイトル）と h2（診断結果）のスタイル */
h1, h2 {
    color: #d8dee9;
    text-align: center;
}

/* 診断結果の哲学者の名前 */
h1 span {
    color: #ebcb8b !important; /* 強調色 */
    border-bottom: 3px solid #ebcb8b;
}

</style>
""", unsafe_allow_html=True)

# --- データベース ---
# 各哲学者の思想を数値化したデータベースに、詳細な「description」を追加
philosopher_database = {
    'プラトン': {
        'scores': {'世界観': -5, '知識': -4, '倫理': 0, '幸福': 0, '人生': -5},
        'description': '古代ギリシャの哲学者。師ソクラテスの教えを受け継ぎ、目に見える不完全な現実世界とは別に、完全で永遠の「イデア界」が存在すると考えました。彼の思想は西洋哲学の源流として、後世に絶大な影響を与え続けています。代表的なキーワードは「イデア論」。'
    },
    'アリストテレス': {
        'scores': {'世界観': 2, '知識': 2, '倫理': 0, '幸福': -2, '人生': -4},
        'description': 'プラトンの弟子であり「万学の祖」。師とは対照的に、現実世界の観察と分析を重視しました。幸福とは富や名声ではなく、理性に従って「よく生きること」そのものであると説き、そのための「徳」を追求しました。論理学や倫理学、政治学など、多くの学問の基礎を築きました。'
    },
    'デカルト': {
        'scores': {'世界観': -4, '知識': -5, '倫理': -1, '幸福': 0, '人生': -2},
        'description': '「我思う、ゆえに我あり」という言葉で知られる近代哲学の父。全てを疑うことから始め、絶対に確実な真理を探求しました。精神と物体を明確に分ける「物心二元論」を提唱し、合理主義の基礎を築きました。'
    },
    'ロック': {
        'scores': {'世界観': 1, '知識': 5, '倫理': 1, '幸福': 0, '人生': 2},
        'description': 'イギリスの哲学者で経験主義の父。「人間の心は生まれた時は白紙（タブラ・ラサ）である」と主張し、全ての知識は五感による経験から得られるとしました。彼の思想は、後の政治思想にも大きな影響を与え、近代民主主義の基礎となりました。'
    },
    'カント': {
        'scores': {'世界観': -4, '知識': -3, '倫理': -5, '幸福': -3, '人生': -3},
        'description': '近代哲学に絶大な影響を与えたドイツの哲学者。合理主義と経験主義を統合し、「人間は何を認識できるのか」を問い直しました。倫理学では、行為の結果ではなく「~すべし」という道徳法則に従う「動機」の正しさを重視する義務論を打ち立てました。'
    },
    'ベンサム': {
        'scores': {'世界観': 3, '知識': 4, '倫理': 5, '幸福': 3, '人生': 1},
        'description': '「最大多数の最大幸福」をスローガンに掲げたイギリスの哲学者。個人の幸福の総和が、社会全体の幸福になると考えました。行為の良し悪しを、それが生み出す「快楽」と「苦痛」の量で測るべきだとする功利主義を提唱し、法学や経済学に影響を与えました。'
    },
    'マルクス': {
        'scores': {'世界観': 5, '知識': 3, '倫理': 4, '幸福': 0, '人生': -3},
        'description': '資本主義社会を徹底的に分析・批判したドイツの思想家。歴史は精神ではなく「物質（特に経済）」によって動くと考える「唯物史観」を提唱しました。主著『資本論』は、20世紀の世界に最も大きな影響を与えた本の一つです。'
    },
    'サルトル': {
        'scores': {'世界観': -2, '知識': 1, '倫理': 2, '幸福': 0, '人生': 5},
        'description': '「実存は本質に先立つ」という言葉で知られるフランスの哲学者。人間は、あらかじめ定められた目的や運命を持たずに生まれ、自らの「自由」な選択によって自分自身を創り上げていく存在であると主張しました。実存主義を代表する思想家です。'
    },
    'マルクス・アウレリウス': {
        'scores': {'世界観': -2, '知識': -2, '倫理': -2, '幸福': -5, '人生': -2},
        'description': '哲学者にしてローマ皇帝という異色の経歴を持つ人物。「自分に変えられない運命は受け入れ、変えられるものだけに集中せよ」と説きました。多忙な責務の中で綴った内省録『自省録』は、ストア派哲学の古典として今も多くの人に読まれています。'
    },
    'エピクロス': {
        'scores': {'世界観': 4, '知識': 3, '倫理': 2, '幸福': 5, '人生': 3},
        'description': '古代ギリシャの哲学者。肉体的な苦痛や精神的な不安から解放された、魂の平穏（アタラクシア）こそが最高の幸福であると考えました。そのため、派手で一時的な快楽ではなく、友人との語らいのような、静かで持続的な快楽を追求することを勧めました。'
    }
}

# --- 初期設定 ---
if 'current_question' not in st.session_state:
    st.session_state.current_question = 1
if 'scores' not in st.session_state:
    st.session_state.scores = {'世界観': 0, '知識': 0, '倫理': 0, '幸福': 0, '人生': 0}

st.title('あなたの哲学者診断')

# --- 質問の定義 ---
questions = {
    1: {'axis': '知識', 'text': '新しい一人用のテーブルを組み立てる時、どうする？', 'A': 'まず説明書をじっくり読む', 'B': 'とりあえず手を動かしながら覚える'},
    2: {'axis': '知識', 'text': '初めて会う人を「理解した」と感じるのは、どんな時？', 'A': '話してみて「なるほど、こういう考え方をする人なんだ」と、その人なりの価値観やルールが見えた時', 'B': '一緒に時間を過ごし、その人の具体的な行動や反応をたくさん見た時'},
    3: {'axis': '知識', 'text': '「料理の腕を上げる」ために最も重要だと思うのは？', 'A': 'なぜその調理法で美味しくなるのか、科学的な理屈を学ぶこと', 'B': 'とにかく色々な料理に挑戦し、何度も失敗しながら舌で味を覚えること'},
    4: {'axis': '倫理', 'text': '道でスマホを拾った。すぐ近くに交番がある。まず頭に浮かぶのは？', 'A': '「持ち主に返すのが『正しい』行いだ」という考え', 'B': '「持ち主は今頃すごく困っているだろうな」という想像'},
    5: {'axis': '倫理', 'text': 'あなたはチームのリーダー。一人のメンバーだけを特別扱いすれば全体の成果が大きく上がる状況。どうする？', 'A': '全員を公平に扱うという「ルール」を優先する', 'B': 'チーム全体の「利益」を最大化するために、特別扱いを検討する'},
    6: {'axis': '倫理', 'text': '「絶対に守るべきこと」は？', 'A': 'どんな状況でも曲げてはいけない「ルール」', 'B': 'みんなが一番幸せになれる「結果」'},
    7: {'axis': '人生', 'text': 'キャリアを選ぶ上で、より大切なのは？', 'A': '自分の才能や適性を見極め、「天職」を見つけること', 'B': '色々な経験を積みながら、自分だけの「キャリア」を創り上げていくこと'},
    8: {'axis': '人生', 'text': '「あの人は成功者だ」と感じるのは、どんな人？', 'A': '社会の中で自分の「役割」を完璧に果たしている人', 'B': '自分の「選択」で、ユニークな生き方を実現している人'},
    9: {'axis': '人生', 'text': 'あなたの人生を一本の「映画」に例えるなら？', 'A': '主人公が自分の「使命」に気づき、それを追い求める物語', 'B': '主人公が数々の「選択」を通して、自分だけの道を作る物語'},
    10: {'axis': '世界観', 'text': '夜空に輝く月を見て、心を動かされるのはなぜ？', 'A': '人間の想像力をかき立てる、何か詩的な「概念」を感じるから', 'B': '地球の引力や光の反射といった、壮大な「物理法則」を感じるから'},
    11: {'axis': '世界観', 'text': '初めてAIが描いた絵を見た。あなたの感想は？', 'A': '「素晴らしい。でも、そこに人間の『魂』や『意識』はあるのかな？」', 'B': '「すごい技術だ。膨大なデータを『計算』してこれを生み出したんだな。」'},
    12: {'axis': '世界観', 'text': 'あなたの「心」はどこにあると思う？', 'A': '体の中にあるけれど、物質とは少し違う特別な「領域」', 'B': '脳という臓器が生み出す、複雑な「電気信号」'},
    13: {'axis': '幸福', 'text': '理想の休日の過ごし方は？', 'A': '普段できない難しい課題に挑戦し、「達成感」に浸る', 'B': '何も考えず、ただ心穏やかに「リラックス」して過ごす'},
    14: {'axis': '幸福', 'text': '急に友達からドタキャンされた。どう気持ちを切り替える？', 'A': '「仕方ない。この時間を別の有意義なことに使おう。」', 'B': '「残念だな。美味しいものでも食べて気分を上げよう。」'},
    15: {'axis': '幸福', 'text': 'あなたにとって「幸せ」とは？', 'A': '困難な状況でも、感情に振り回されない「心の平穏」', 'B': '悩みや苦しみがなく、満ち足りた「楽しい時間」'}
}

# --- アプリ本体 ---
q_num = st.session_state.current_question

if q_num <= len(questions):
    q = questions[q_num]
    st.subheader(f'質問{q_num}：{q["text"]}')
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button(f'A: {q["A"]}', use_container_width=True):
            st.session_state.scores[q['axis']] -= 1
            st.session_state.current_question += 1
            st.rerun()
    with col2:
        if st.button(f'B: {q["B"]}', use_container_width=True):
            st.session_state.scores[q['axis']] += 1
            st.session_state.current_question += 1
            st.rerun()

else:
    st.subheader('診断結果')
    
    user_scores_dict = st.session_state.scores
    user_scores = np.array(list(user_scores_dict.values()))
    
    closest_philosopher = ''
    min_distance = float('inf')
    
    for name, profile in philosopher_database.items():
        philosopher_scores = np.array(list(profile['scores'].values()))
        distance = np.linalg.norm(user_scores - philosopher_scores)
        
        if distance < min_distance:
            min_distance = distance
            closest_philosopher = name
            
    st.title(f'あなたに最も近い思想家は…【{closest_philosopher}】です！')
    
    # --- 解説文を表示する部分 ---
    st.markdown("---") #区切り線
    st.write(philosopher_database[closest_philosopher]['description'])
    st.markdown("---") #区切り線
    
    if st.button('もう一度診断する'):
        st.session_state.current_question = 1
        st.session_state.scores = {'世界観': 0, '知識': 0, '倫理': 0, '幸福': 0, '人生': 0}
        st.rerun()