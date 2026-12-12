from pathlib import Path
import shutil
import sys

project=Path(sys.argv[1])
root=project/"app/src/main/java"
p=root/"com/mdo/kelvinmeter/MainActivity.kt"
s=p.read_text()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n:
        raise SystemExit(f"Fluid anchor mismatch: {a[:90]}")
    s=s.replace(a,b)

dest=root/"com/mdovideo/fluid/FluidViews.kt"
dest.parent.mkdir(parents=True,exist_ok=True)
shutil.copyfile(Path(__file__).resolve().parents[1]/"design-system/FluidViews.kt",dest)
rep("package com.mdo.kelvinmeter\n","package com.mdo.kelvinmeter\n\nimport com.mdovideo.fluid.FluidViews\n")
rep("setPadding(dp(16), dp(32), dp(16), dp(24))","setPadding(dp(16), dp(16), dp(16), dp(24))")
rep('text = "Kelvin"\n            setPadding(dp(8), 0, dp(8), 0)','text = "Kelvin"\n            setTypeface(typeface, Typeface.BOLD)\n            setPadding(dp(4), 0, dp(4), 0)')
rep('        root.addView(card(previewInner))','        val previewCard = card(previewInner)')
rep('        root.addView(card(resInner))','        root.addView(card(resInner, true))\n        root.addView(previewCard)')
rep('setPadding(dp(20), dp(20), dp(20), dp(20))','setPadding(dp(16), dp(18), dp(16), dp(16))')
rep('            textSize = 64f','            textSize = 56f')
rep('        root.addView(card(infoText))','        root.addView(TextView(this).apply {\n            text = "Dettagli della misurazione"\n            setTextAppearance(MR.style.TextAppearance_Material3_TitleMedium)\n            setTextColor(col.onSurface)\n            setTypeface(typeface, Typeface.BOLD)\n            setPadding(dp(4), dp(4), dp(4), dp(8))\n        })\n        root.addView(card(infoText))')
rep("""    private fun card(content: View): MaterialCardView = MaterialCardView(this).apply {
        radius = dp(28).toFloat()
        cardElevation = 0f
        strokeWidth = 0
        setCardBackgroundColor(col.cardBg)
        addView(content)
        layoutParams = LinearLayout.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
        ).apply { bottomMargin = dp(12) }
    }""","""    private fun card(content: View, hero: Boolean = false): LinearLayout = LinearLayout(this).apply {
        orientation = LinearLayout.VERTICAL
        background = FluidViews.panel(this@MainActivity,col.cardBg,col.surface,col.onPrimaryContainer,col.onSurface,if(hero) 24 else 20,hero)
        clipToOutline = true
        addView(content,LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,ViewGroup.LayoutParams.WRAP_CONTENT))
        layoutParams = LinearLayout.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT
        ).apply { bottomMargin = dp(10) }
    }""")
p.write_text(s)
print("KelvinMeter Fluid dashboard applied; Camera2 and measurement untouched")
