from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def set_cell_border(cell, top=True, bottom=True, left=True, right=True):
    """设置单元格边框（简化版，仅用于表格）"""
    # 此处不写复杂边框，保持默认即可，或者留空
    pass

def main():
    doc = Document()

    # 标题
    title = doc.add_heading('王欢', level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 基本信息表格
    doc.add_heading('基本信息', level=2)
    table = doc.add_table(rows=5, cols=2)
    table.style = 'Table Grid'
    info = [
        ('姓名', '王欢'),
        ('电话', '15800598839'),
        ('邮箱', '15800598839@163.com'),
        ('求职状态', '在职，看新机会（最快1周入职）'),
        ('目标岗位', '服务端测试 / 接口自动化测试（15-18K）'),
    ]
    for i, (k, v) in enumerate(info):
        table.cell(i, 0).text = k
        table.cell(i, 1).text = v

    # 自我评价
    doc.add_heading('自我评价', level=2)
    doc.add_paragraph('3年+服务端测试经验 | 擅长接口自动化与质量效率提升')
    p = doc.add_paragraph()
    p.add_run('• 接口自动化：').bold = True
    p.add_run('精通 pytest + requests 框架，独立负责核心业务模块的API自动化测试用例编写与维护，累计维护用例100+，覆盖核心接口30+。')
    p = doc.add_paragraph()
    p.add_run('• 服务端测试：').bold = True
    p.add_run('深度参与 TikTok 本地生活（LBS/Nearby）、ToB客服平台等服务端项目，负责功能、接口、数据一致性及弱网/定位等专项测试。')
    p = doc.add_paragraph()
    p.add_run('• 效率工具：').bold = True
    p.add_run('熟练利用 AI 辅助编程（Copilot/ChatGPT）生成脚本骨架，将脚本编写效率提升50%以上；独立完成调试、优化及持续集成。')
    p = doc.add_paragraph()
    p.add_run('• 数据库与Linux：').bold = True
    p.add_run('熟练使用 MySQL、MongoDB 进行数据预置与校验；掌握 Linux 常用命令，辅助日志分析和问题定位。')
    p = doc.add_paragraph()
    p.add_run('• 目标：').bold = True
    p.add_run('希望从外包转入正式岗，寻求稳定长期发展，可快速到岗。')

    # 技术栈
    doc.add_heading('技术栈', level=2)
    tech = doc.add_paragraph()
    tech.add_run('编程语言：').bold = True
    tech.add_run('Python（pytest + requests）\n')
    tech.add_run('自动化框架：').bold = True
    tech.add_run('pytest、Postman、JMeter（基础）\n')
    tech.add_run('数据库：').bold = True
    tech.add_run('MySQL、MongoDB、Oracle\n')
    tech.add_run('工具链：').bold = True
    tech.add_run('Git、Jenkins、Charles、ADB、Linux\n')
    tech.add_run('AI辅助：').bold = True
    tech.add_run('Copilot、ChatGPT（脚本生成/调试）')

    # 工作经历
    doc.add_heading('工作经历', level=2)

    # 公司1
    p = doc.add_paragraph()
    p.add_run('亿达科创科技有限公司（外包驻场：字节跳动/TikTok） | 测试开发工程师').bold = True
    doc.add_paragraph('2021.05 – 至今', style='Intense Quote')

    doc.add_paragraph('项目一：TikTok本地生活服务（LBS / Nearby）', style='List Bullet')
    doc.add_paragraph('• 负责 TikTok 端内 Nearby、GPS 等 LBS 功能的全流程质量保障，涵盖功能测试、多端兼容性（Android/iOS）、弱网环境及定位准确性测试。')
    doc.add_paragraph('• 主导 Nearby 开国项目（10+ 国家分批上线），独立完成测试计划、用例设计、埋点验证及上线跟进，保障项目按时高质量交付。')
    doc.add_paragraph('• 接口自动化：基于 pytest + requests 编写并维护核心 API 自动化用例，集成至 Git + Jenkins 流水线，实现每日回归，显著缩短回归时间。')
    doc.add_paragraph('• 产出标准排查指南，将同类问题平均排查时间缩短 20%。')

    doc.add_paragraph('项目二：客服中台（QA Bot + 离线工作台）', style='List Bullet')
    doc.add_paragraph('• 参与 Knowledge-based Chatbot 项目，负责测试计划、用例设计及 P0 级 API 自动化脚本编写。')
    doc.add_paragraph('• 负责离线工作台（Offline Workbench）测试，验证多渠道反馈（在线/离线/邮件）聚合逻辑及数据准确性。')
    doc.add_paragraph('• oncall 值班，主动跟踪线上问题并推动修复，保障客服系统稳定性。')

    # 公司2
    p = doc.add_paragraph()
    p.add_run('弘毅之行信息技术公司 | 测试工程师').bold = True
    doc.add_paragraph('2019.05 – 2021.04', style='Intense Quote')
    doc.add_paragraph('• 负责学而思网校大班直播业务线（理科）的质量保障，重点覆盖互动答题、语音连麦、临场互动等高并发场景。')
    doc.add_paragraph('• 独立完成课下考试报告模块的接口测试（Postman）及多端推送验证（App push + 微信公众号）。')
    doc.add_paragraph('• 参与故障演练测试，验证系统容灾策略，提升系统健壮性。')

    # 重点项目经验
    doc.add_heading('重点项目经验', level=2)

    proj = [
        ('Nearby 开国（TikTok LBS 服务）', '全流程质量负责人，从需求评审到上线跟踪', '测试计划、功能用例、埋点方案、API自动化脚本', '保障10+国家顺利上线，排查效率提升20%'),
        ('QA Bot 接入对话策略（客服机器人）', '测试计划、P0用例自动化、oncall', '支撑转人工率从90.47%降至61.51%，月均减少92万人工工单'),
        ('离线工作台（Offline Workbench）', '测试设计、API自动化、线上问题跟踪', '打通多渠道反馈，提升客服处理效率'),
        ('学而思网校大班整合（直播+辅导）', '理科直播业务线质量保障，覆盖互动答题、语音连麦、数据准确性', '支撑百万用户同时在线，保证直播质量稳定'),
    ]
    for name, duty, result in proj:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(name).bold = True
        doc.add_paragraph(f'职责：{duty}')
        doc.add_paragraph(f'成果：{result}')

    # 教育背景
    doc.add_heading('教育背景', level=2)
    edu_table = doc.add_table(rows=3, cols=5)
    edu_table.style = 'Table Grid'
    headers = ['时间', '学校', '专业', '学历类型', '状态']
    for i, h in enumerate(headers):
        edu_table.cell(0, i).text = h
    edu_data = [
        ('2023.03 – 2026.07', 'XX大学（函授）', '计算机科学与技术', '本科（非全日制）', '预计2026年7月毕业'),
        ('2018.09 – 2019.09', '西安电子大学', '计算机应用', '大专（网络教育）', '已毕业'),
    ]
    for row_idx, row in enumerate(edu_data, start=1):
        for col_idx, val in enumerate(row):
            edu_table.cell(row_idx, col_idx).text = val
    doc.add_paragraph('注：学信网可查，本科毕业证7月到手。')

    # 其他信息
    doc.add_heading('其他信息', level=2)
    doc.add_paragraph('语言/证书：普通话流利，英语读写基础（能看懂技术文档）')
    doc.add_paragraph('兴趣爱好：技术博客阅读、开源社区潜水')

    # 保存文件
    doc.save('王欢_简历.docx')
    print("✅ 简历已生成：王欢_简历.docx")

if __name__ == '__main__':
    main()