#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
梅花易数算卦小程序
根据当前时间起卦，解读卦象
"""

import streamlit as st
from datetime import datetime
import random

# 八卦基本信息
BAGUA = {
    1: {"name": "乾", "symbol": "☰", "element": "天", "nature": "刚健"},
    2: {"name": "兑", "symbol": "☱", "element": "泽", "nature": "喜悦"},
    3: {"name": "离", "symbol": "☲", "element": "火", "nature": "光明"},
    4: {"name": "震", "symbol": "☳", "element": "雷", "nature": "震动"},
    5: {"name": "巽", "symbol": "☴", "element": "风", "nature": "顺从"},
    6: {"name": "坎", "symbol": "☵", "element": "水", "nature": "险陷"},
    7: {"name": "艮", "symbol": "☶", "element": "山", "nature": "停止"},
    8: {"name": "坤", "symbol": "☷", "element": "地", "nature": "柔顺"},
}

# 六十四卦名称
HEXAGRAM_NAMES = {
    "乾乾": "乾为天", "兑兑": "兑为泽", "离离": "离为火", "震震": "震为雷",
    "巽巽": "巽为风", "坎坎": "坎为水", "艮艮": "艮为山", "坤坤": "坤为地",
    "乾兑": "天泽履", "乾离": "天火同人", "乾震": "天雷无妄", "乾巽": "天风姤",
    "乾坎": "天水讼", "乾艮": "天山遁", "乾坤": "天地否",
    "兑乾": "泽天夬", "兑离": "泽火革", "兑震": "泽雷随", "兑巽": "泽风大过",
    "兑坎": "泽水困", "兑艮": "泽山咸", "兑坤": "泽地萃",
    "离乾": "火天大有", "离兑": "火泽睽", "离震": "火雷噬嗑", "离巽": "火风鼎",
    "离坎": "火水未济", "离艮": "火山旅", "离坤": "火地晋",
    "震乾": "雷天大壮", "震兑": "雷泽归妹", "震离": "雷火丰", "震巽": "雷风恒",
    "震坎": "雷水解", "震艮": "雷山小过", "震坤": "雷地豫",
    "巽乾": "风天小畜", "巽兑": "风泽中孚", "巽离": "风火家人", "巽震": "风雷益",
    "巽坎": "风水涣", "巽艮": "风山渐", "巽坤": "风地观",
    "坎乾": "水天需", "坎兑": "水泽节", "坎离": "水火既济", "坎震": "水雷屯",
    "坎巽": "水风井", "坎艮": "水山蹇", "坎坤": "水地比",
    "艮乾": "山天大畜", "艮兑": "山泽损", "艮离": "山火贲", "艮震": "山雷颐",
    "艮巽": "山风蛊", "艮坎": "山水蒙", "艮坤": "山地剥",
    "坤乾": "地天泰", "坤兑": "地泽临", "坤离": "地火明夷", "坤震": "地雷复",
    "坤巽": "地风升", "坤坎": "地水师", "坤艮": "地山谦",
}

# 卦象解读
HEXAGRAM_INTERPRETATIONS = {
    "乾为天": "大吉之卦。天道刚健，万物始创。宜积极进取，但不可过于刚强。",
    "坤为地": "吉卦。地道柔顺，承载万物。宜守正待时，以柔克刚。",
    "水天需": "中吉。等待时机，不可轻进。耐心筹备，终有所成。",
    "天水讼": "凶卦。争执口舌，宜和解退让。不可逞强好胜。",
    "地天泰": "大吉。天地交泰，万物通顺。诸事亨通，宜把握良机。",
    "天地否": "凶卦。天地不交，闭塞不通。宜守静待时，不可妄动。",
    "火天大有": "大吉。如日中天，收获丰盛。宜广施恩德，不可骄傲。",
    "天火同人": "吉卦。与人同心，众志成城。宜团结协作，共谋发展。",
    "山天大畜": "吉卦。积蓄力量，待时而动。宜学习进修，厚积薄发。",
    "天山遁": "小凶。退避隐忍，等待时机。宜收敛锋芒，不可强求。",
    "雷天大壮": "中吉。声势浩大，进展迅速。宜谨慎行事，不可冒进。",
    "天雷无妄": "中平。顺其自然，不可妄为。宜守正安分，避免意外。",
    "风天小畜": "小吉。小有积蓄，力量尚弱。宜耐心等待，不可急躁。",
    "天风姤": "小凶。不期而遇，需谨慎对待。宜防小人，不可轻信。",
    "水地比": "吉卦。亲密相助，众志成城。宜团结合作，共图大业。",
    "地水师": "中平。兴师动众，需谨慎用兵。宜慎重决策，不可轻率。",
    "地火明夷": "凶卦。光明受损，处境艰难。宜隐忍待时，不可硬抗。",
    "火地晋": "吉卦。旭日东升，步步高升。宜积极进取，把握机遇。",
    "雷地豫": "吉卦。欢乐祥和，顺时而动。宜把握良机，不可懈怠。",
    "地雷复": "吉卦。冬去春来，万物复苏。宜重新开始，把握新生。",
    "风地观": "中平。观察等待，了解情况。宜审慎思考，不可盲动。",
    "地风升": "吉卦。循序渐进，步步高升。宜稳步前进，不可急躁。",
    "泽地萃": "吉卦。人才荟萃，众志成城。宜广纳贤才，共同发展。",
    "地泽临": "吉卦。亲临指导，事半功倍。宜主动出击，把握主动。",
    "山风蛊": "凶卦。积弊已久，需要改革。宜革故鼎新，不可因循。",
    "风山渐": "吉卦。循序渐进，水到渠成。宜稳步发展，不可冒进。",
    "天泽履": "中平。如履薄冰，需谨慎行事。宜小心谨慎，不可大意。",
    "泽天夬": "中吉。决断时刻，当机立断。宜果断行动，不可犹豫。",
    "泽火革": "吉卦。革故鼎新，与时俱进。宜改革创新，不可守旧。",
    "火泽睽": "小凶。意见相左，需要沟通。宜求同存异，不可固执。",
    "雷泽归妹": "凶卦。名分不正，难以长久。宜端正态度，不可苟且。",
    "泽雷随": "吉卦。随遇而安，顺势而为。宜灵活变通，不可固执。",
    "山泽损": "中平。损失一些，换取更大。宜舍小取大，不可贪心。",
    "泽山咸": "吉卦。感应相通，情意相投。宜真诚相待，不可虚伪。",
    "泽水困": "凶卦。困顿艰难，需要突破。宜寻求变化，不可坐以待毙。",
    "水泽节": "中平。节制约束，适可而止。宜把握分寸，不可过度。",
    "水雷屯": "凶卦。初生艰难，需要耐心。宜积蓄力量，不可冒进。",
    "雷水解": "吉卦。困难解除，豁然开朗。宜把握机会，不可错过。",
    "风雷益": "吉卦。增益进步，日新月异。宜积极进取，不可懈怠。",
    "雷风恒": "吉卦。持之以恒，终有所成。宜坚持不懈，不可半途而废。",
    "雷火丰": "大吉。丰收盛大有成就。宜把握良机，不可骄傲。",
    "火山旅": "小凶。漂泊不定，需要安定。宜寻求稳定，不可浮躁。",
    "火雷噬嗑": "中平。需要决断，消除障碍。宜果断处理，不可拖延。",
    "山火贲": "小吉。文饰美化，注重外表。宜内外兼修，不可虚荣。",
    "火风鼎": "吉卦。鼎新革故，成就大业。宜改革创新，不可守旧。",
    "风火家人": "吉卦。家庭和睦，万事兴旺。宜重视家庭，团结一心。",
    "风水涣": "中平。涣散人心，需要凝聚。宜团结一心，不可分裂。",
    "水风井": "中平。井养不穷，需要挖掘。宜深入探索，不可浅尝。",
    "雷山小过": "小凶。小有过错，需要改正。宜谨慎行事，不可大意。",
    "山雷颐": "中平。颐养身心，需要调养。宜注意休息，不可过度。",
    "山风蛊": "凶卦。积弊已久，需要改革。宜革故鼎新，不可因循。",
    "风山渐": "吉卦。循序渐进，水到渠成。宜稳步发展，不可冒进。",
    "水火既济": "吉卦。大功告成，需要守成。宜保持现状，不可冒进。",
    "火水未济": "中平。尚未成功，需要努力。宜继续奋斗，不可放弃。",
    "山水蒙": "凶卦。蒙昧不明，需要启蒙。宜学习求知，不可自满。",
    "水山蹇": "凶卦。艰难险阻，需要克服。宜寻求帮助，不可硬抗。",
    "山地剥": "凶卦。剥落衰败，需要重建。宜重新规划，不可固执。",
    "山天大畜": "吉卦。积蓄力量，待时而动。宜学习进修，厚积薄发。",
    "天泽履": "中平。如履薄冰，需谨慎行事。宜小心谨慎，不可大意。",
}

def get_gua_number(year, month, day, hour):
    """根据年月日时计算卦数"""
    # 梅花易数起卦法
    upper_gua = (year + month + day) % 8
    if upper_gua == 0:
        upper_gua = 8
    
    lower_gua = (year + month + day + hour) % 8
    if lower_gua == 0:
        lower_gua = 8
    
    moving_line = (year + month + day + hour) % 6
    if moving_line == 0:
        moving_line = 6
    
    return upper_gua, lower_gua, moving_line

def get_hexagram_name(upper, lower):
    """根据上下卦获取卦名"""
    key = BAGUA[upper]["name"] + BAGUA[lower]["name"]
    return HEXAGRAM_NAMES.get(key, "未知卦")

def interpret_hexagram(hexagram_name, question):
    """解读卦象"""
    base_interpretation = HEXAGRAM_INTERPRETATIONS.get(hexagram_name, 
        "此卦象较为特殊，需要结合具体情况分析。建议您保持平和心态，顺势而为。")
    
    # 根据问题类型给出更具体的建议
    if "工作" in question or "事业" in question or "职业" in question:
        return f"【事业运势】{base_interpretation} 在工作方面，建议您根据实际情况灵活应对。"
    elif "感情" in question or "婚姻" in question or "恋爱" in question:
        return f"【感情运势】{base_interpretation} 在感情方面，真诚相待最重要。"
    elif "财运" in question or "钱财" in question or "投资" in question:
        return f"【财运运势】{base_interpretation} 在财运方面，建议谨慎理财，不可贪心。"
    elif "健康" in question or "身体" in question:
        return f"【健康运势】{base_interpretation} 在健康方面，注意休息，保持良好心态。"
    elif "考试" in question or "学习" in question:
        return f"【学业运势】{base_interpretation} 在学习方面，努力付出会有回报。"
    else:
        return f"【综合运势】{base_interpretation}"

def main():
    st.set_page_config(
        page_title="梅花易数算卦",
        page_icon="🔮",
        layout="centered"
    )
    
    st.title("🔮 梅花易数算卦")
    st.markdown("---")
    
    # 侧边栏显示当前时间
    with st.sidebar:
        st.header("📅 当前时间")
        now = datetime.now()
        st.write(f"**公历**: {now.strftime('%Y年%m月%d日 %H:%M:%S')}")
        
        # 农历简化处理（实际应该用农历库）
        st.write("**时辰**: ", end="")
        hour = now.hour
        if 23 <= hour or hour < 1:
            st.write("子时")
        elif 1 <= hour < 3:
            st.write("丑时")
        elif 3 <= hour < 5:
            st.write("寅时")
        elif 5 <= hour < 7:
            st.write("卯时")
        elif 7 <= hour < 9:
            st.write("辰时")
        elif 9 <= hour < 11:
            st.write("巳时")
        elif 11 <= hour < 13:
            st.write("午时")
        elif 13 <= hour < 15:
            st.write("未时")
        elif 15 <= hour < 17:
            st.write("申时")
        elif 17 <= hour < 19:
            st.write("酉时")
        elif 19 <= hour < 21:
            st.write("戌时")
        else:
            st.write("亥时")
    
    # 主界面
    st.markdown("### 🙏 请输入您的问题")
    question = st.text_area(
        "心中默念问题后输入",
        placeholder="例如：我最近的工作运势如何？这段感情会有结果吗？...",
        height=100
    )
    
    if st.button("🔮 开始起卦", type="primary", use_container_width=True):
        if not question.strip():
            st.warning("请先输入您的问题～")
        else:
            # 获取当前时间
            now = datetime.now()
            year = now.year
            month = now.month
            day = now.day
            hour = now.hour
            
            # 起卦
            upper_gua, lower_gua, moving_line = get_gua_number(year, month, day, hour)
            
            # 获取卦象信息
            upper_info = BAGUA[upper_gua]
            lower_info = BAGUA[lower_gua]
            hexagram_name = get_hexagram_name(upper_gua, lower_gua)
            
            # 显示结果
            st.markdown("---")
            st.success("✨ 起卦完成！")
            
            # 显示卦象
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.markdown("### 卦象")
                st.write(f"**上卦**: {upper_info['symbol']} {upper_info['name']}（{upper_info['element']}）")
                st.write(f"**下卦**: {lower_info['symbol']} {lower_info['name']}（{lower_info['element']}）")
                st.write(f"**动爻**: 第{moving_line}爻")
                st.markdown(f"## {hexagram_name}")
            
            # 解读
            st.markdown("---")
            st.markdown("### 📖 卦象解读")
            interpretation = interpret_hexagram(hexagram_name, question)
            st.info(interpretation)
            
            # 问题显示
            st.markdown("---")
            st.markdown("### ❓ 您的问题")
            st.write(f"_{question}_")
            
            # 免责声明
            st.markdown("---")
            st.caption("⚠️ 温馨提示：本程序仅供娱乐参考，请勿迷信。人生掌握在自己手中，努力才是最重要的！")

if __name__ == "__main__":
    main()
