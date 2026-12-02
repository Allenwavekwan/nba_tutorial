html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>A Final Thought</title>
<style>
:root{--or:#F7941D;--bl:#1D428A;--dk:#0d0d0d;--cd:#1a1a2e;--bd:#2a2a4a;--tx:#e8e8e8;--mt:#aaaaaa;}
*{box-sizing:border-box;margin:0;padding:0;}
html{scroll-behavior:smooth;}
body{font-family:'Segoe UI',system-ui,sans-serif;background:var(--dk);color:var(--tx);line-height:1.75;min-height:100vh;display:flex;flex-direction:column;justify-content:center;align-items:center;}
main{max-width:680px;width:100%;padding:48px 24px 64px;}
.eyebrow{text-align:center;font-size:.72rem;letter-spacing:3px;text-transform:uppercase;color:var(--mt);margin-bottom:24px;}
h1{text-align:center;font-size:clamp(1.5rem,4vw,2.2rem);font-weight:900;color:#fff;line-height:1.35;margin-bottom:40px;}
h1 span{color:var(--or);}
.block{background:var(--cd);border-left:4px solid var(--or);border-radius:0 12px 12px 0;padding:22px 24px;margin-bottom:20px;transition:transform .2s;}
.block:hover{transform:translateX(4px);}
.block .icon{font-size:1.4rem;margin-bottom:8px;display:block;}
.block p{font-size:.97rem;color:var(--tx);line-height:1.85;}
.block p strong{color:var(--or);}
.block p em{color:var(--mt);font-style:italic;}
.final{text-align:center;margin-top:44px;padding:40px 28px;background:linear-gradient(135deg,rgba(29,66,138,.2),rgba(247,148,29,.08));border:1px solid rgba(247,148,29,.3);border-radius:16px;}
.final p{font-size:1.05rem;color:#fff;line-height:2.1;}
.final strong{color:var(--or);font-size:1.1rem;}
.sign{display:block;margin-top:22px;font-size:.82rem;color:var(--mt);font-style:italic;}
.ball{text-align:center;font-size:3rem;margin-bottom:14px;animation:spin 6s linear infinite;display:inline-block;}
@keyframes spin{0%{transform:rotate(0deg)}100%{transform:rotate(360deg)}}
@media(max-width:600px){main{padding:28px 16px 48px;}}
</style>
</head>
<body>
<main>
  <div class="eyebrow">&mdash; A Final Thought &mdash;</div>
  <h1>The Best Things Don&#8217;t Always<br><span>Click at First Glance</span></h1>

  <div class="block">
    <span class="icon">&#127919;</span>
    <p><strong>Nikola Joki&#263;</strong> was drafted 41st &mdash; while a Taco Bell commercial was playing on the broadcast. Every team passed on him. He looked slow. Unimpressive. Easy to overlook. Today he is widely considered the most gifted basketball player on the planet. <em>Sometimes what looks ordinary at first glance turns out to be the most extraordinary thing in the room.</em></p>
  </div>

  <div class="block">
    <span class="icon">&#9986;&#65039;</span>
    <p><strong>Michael Jordan</strong> was cut from his high school varsity team. The coach simply didn&#8217;t see it. The spark wasn&#8217;t obvious enough. Jordan went home and cried in his room &mdash; then came back and used that rejection as fuel every single day for the rest of his career. Six championships later, that coach&#8217;s decision became the most famous mistake in sports history. <em>A &#8220;no&#8221; is never the final verdict. It is just the beginning of a better story.</em></p>
  </div>

  <div class="block">
    <span class="icon">&#127936;</span>
    <p><strong>The game itself</strong> &mdash; almost everyone who truly loves basketball says the same thing: <em>&#8220;I didn&#8217;t get it at first.&#8221;</em> The first game felt confusing. The rules felt arbitrary. The names meant nothing. And then &mdash; one moment, one play, one story &mdash; something clicked. And suddenly they couldn&#8217;t imagine life without it. <em>The best things rarely announce themselves loudly. They quietly grow on you, until one day you realise they were always the best part.</em></p>
  </div>

  <div class="final">
    <div><span class="ball">&#127936;</span></div>
    <p>
      The greatest connections &mdash; in basketball and in life &mdash;<br>
      are rarely love at first sight.<br><br>
      <strong>They are love at second look.<br>At third conversation.<br>At the moment someone finally sees what was there all along.</strong>
    </p>
    <span class="sign">Thanks for reading. &#127936;</span>
  </div>

</main>
</body>
</html>"""

with open("/Users/Allenwavekwan/Projects/nba_tutorial/index.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Done!", len(html), "chars")
