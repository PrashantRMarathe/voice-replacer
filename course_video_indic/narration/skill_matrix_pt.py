"""skill_matrix in Portuguese, made from the Hindi lesson with tools/translate_lesson.py:
same pages, visuals and numbers. Voice: Microsoft Portuguese neural female voice (pt-BR-FranciscaNeural).

  bash tools/build_hindi.sh skill_matrix_pt --force     voice + level + sync
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_lib  # noqa: E402
import pronounce  # noqa: E402

ID = "sk_pt"
NAME = "skill_matrix_pt"
LANG = "pt"
VOICE = "pt-BR-FranciscaNeural"   # female (user, 2 Nov 2026)

# English on screen/captions -> Portuguese script for the voice. Longest first.
SPOKEN = {
    "Skill Training Matrix": "squíl trêinin mêitrix",
    "One Point Lesson": "uân póint léssom",
    "Dojo": "Dôdjo",
    "TAKT": "táct",
    "SOP": "ésse ó pê",
}


def say(text: str) -> str:
    for en in sorted(SPOKEN, key=len, reverse=True):
        text = re.sub(rf"(?<![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF]){re.escape(en)}(?![A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF])", SPOKEN[en], text)
    return pronounce.fix(text, LANG)


INTRO_SCRIPT = (
    "Segunda de manhã. Bala liga dizendo que está doente. Ele é o único que sabe ajustar o "
    "foco da lente. Às dez horas, a célula de câmeras inteira parou. Já viu isso? Nesta aula, "
    "você vai aprender a Skill Training Matrix. Vai ver quem realmente faz cada tarefa, onde "
    "estão as lacunas e como fechá-las. Vamos seguir Vikram, líder de célula, montando uma "
    "para a equipe dele."
)
OUTRO_SCRIPT = (
    "Então, três coisas para lembrar. A matriz de habilidades mostra capacidade demonstrada, "
    "não presença. Conte reservas qualificados para cada tarefa crítica, em cada turno. E "
    "mantenha-a viva, com evidência por trás de cada nota. Sua ação desta semana: liste seus "
    "três postos mais críticos e conte os qualificados em cada um. Ótimo trabalho ao concluir "
    "esta aula. A seguir, você vai aprender o TAKT time, o ritmo da sua linha."
)

# One story thread: Vikram's network-camera cell. Operators Asha, Bala, Chitra,
# Deepa; skills ESD, PCB assembly, lens focus, test, packing; L0-L4, L3 = qualified.
# Each page: title, 2-4 on-screen points (text, cue = the phrase in the script where
# the box appears), a worked example (+ example_cue) and the spoken script.
PAGES = [
    {
        "key": "p01", "num": 1, "title": "What a Skill Matrix Is",
        "points": [("Who can do which job, and how well", "quem faz cada tarefa"),
                   ("The proven level for each person", "Ela mostra o nível comprovado"),
                   ("The gaps", "E mostra as lacunas"),
                   ("Not an attendance sheet", "Não é uma folha de presença")],
        "example": "Vikram's cell: board assembly, lens focus, test and packing — with approved backups for "
                   "each.",
        "example_cue": "A célula de Vikram tem",
        "script": "A ideia é esta. Uma Skill Training Matrix é um registro visual de quem faz cada tarefa, "
                  "e quão bem. Ela mostra o nível comprovado de cada pessoa, em cada operação. E mostra as "
                  "lacunas. Não é uma folha de presença, nem uma lista de cursos. A célula de Vikram tem "
                  "montagem de placa, foco da lente, teste e embalagem. A matriz mostra os reservas "
                  "aprovados de cada uma. Por que isso importa tanto na sua linha?",
    },
    {
        "key": "p02", "num": 2, "title": "Why It Matters",
        "points": [("Plan staffing, cover absences, balance", "Supervisores a usam"),
                   ("Confirm competence on critical steps", "A Qualidade a usa"),
                   ("A clear path to grow", "E as pessoas veem")],
        "example": "Skilled at feeder setup ≠ authorized to release a program. Two different skills.",
        "example_cue": "Um técnico pode ser hábil",
        "script": "Porque liga suas pessoas aos resultados. Supervisores a usam para planejar a equipe, "
                  "cobrir faltas e balancear a linha. A Qualidade a usa para confirmar quem é competente "
                  "nas etapas críticas. E as pessoas veem um caminho claro para crescer. Um ponto sutil. Um "
                  "técnico pode ser hábil na preparação do alimentador, mas não autorizado a liberar um "
                  "programa. São duas habilidades diferentes. Quais três postos sofreriam mais sem o único "
                  "especialista?",
    },
    {
        "key": "p03", "num": 3, "title": "Matrix Structure",
        "points": [("Rows: people", "As pessoas ficam nas linhas"),
                   ("Columns: skills", "As habilidades, nas colunas"),
                   ("Each cell: level + last assessed", "Cada célula mostra"),
                   ("Each skill linked to its SOP", "Cada habilidade se liga"),
                   ("Don't lump tasks into one skill", "Nunca junte tarefas diferentes")],
        "example": "Production keeps it current; trainers assess; Quality validates the critical skills.",
        "example_cue": "A Produção mantém a matriz",
        "script": "A estrutura é simples. As pessoas ficam nas linhas. As habilidades, nas colunas. Cada "
                  "célula mostra o nível da pessoa e a data da última avaliação. Cada habilidade se liga ao "
                  "seu SOP e mostra sua criticidade. A Produção mantém a matriz atualizada. Os instrutores "
                  "avaliam, e a Qualidade valida as habilidades críticas. E uma regra. Nunca junte tarefas "
                  "diferentes numa só habilidade para o quadro parecer cheio. E o que significam os níveis?",
    },
    {
        "key": "p04", "num": 4, "title": "Proficiency Levels L0–L4",
        "points": [("L0 not trained", "Nível zero é"),
                   ("L1 understands safety and sequence", "Nível um é"),
                   ("L2 works under supervision", "Nível dois é"),
                   ("L3 qualified to work alone", "Nível três é"),
                   ("L4 trains others, troubleshoots", "Nível quatro é")],
        "example": "A level isn't a permit: machine and safety authorization are recorded separately.",
        "example_cue": "Mas nível não é permissão",
        "script": "Use uma escala de cinco níveis. Nível zero é sem treinamento. Nível um é entender a "
                  "segurança, a sequência e os riscos principais. Nível dois é fazer sob supervisão. Nível "
                  "três é trabalhar sozinho, qualificado, dentro do tempo de ciclo e dos limites de "
                  "qualidade. Nível quatro é treinar outros e resolver problemas. Mas nível não é "
                  "permissão. Autorização de máquina e de segurança se registra à parte. Quais habilidades "
                  "vêm primeiro?",
    },
    {
        "key": "p05", "num": 5, "title": "Find the Critical Skills",
        "points": [("Map every step and its SOP", "Liste cada etapa"),
                   ("Flag safety, quality, customer impact", "Depois marque as habilidades"),
                   ("Rate impact, difficulty, backups", "Avalie o impacto"),
                   ("Minimum qualified headcount per shift", "defina um mínimo de pessoas qualificadas")],
        "example": "Vikram's cell: lens focus and firmware flashing rank highest; carton handling ranks "
                   "lower.",
        "example_cue": "Na célula de Vikram",
        "script": "Comece pelo mapa do processo. Liste cada etapa e o SOP que a rege. Depois marque as "
                  "habilidades onde um erro afeta a segurança, a qualidade ou o cliente. Avalie o impacto, "
                  "a dificuldade de aprender e quantos reservas você tem. Na célula de Vikram, foco da "
                  "lente e gravação de firmware lideram. Um ajuste errado ali chega ao cliente. Manuseio de "
                  "caixas fica abaixo. Para cada habilidade crítica, defina um mínimo de pessoas "
                  "qualificadas por turno.",
    },
    {
        "key": "p06", "num": 6, "title": "Assessing Real Skill",
        "points": [("Brief theory check", "Verifique a teoria rapidamente"),
                   ("Watch real cycles + one abnormal situation", "Observe vários ciclos reais"),
                   ("Record date, assessor, results", "Registre a data")],
        "example": "A test operator passed the theory but kept missing failed serial scans — she stays at "
                   "level two.",
        "example_cue": "Uma operadora de teste de Vikram",
        "script": "Agora, como saber se alguém está mesmo no nível três? Teste o que a pessoa faz de fato. "
                  "Verifique a teoria rapidamente, depois veja a prática. Observe vários ciclos reais e "
                  "pelo menos uma situação anormal. Registre a data, o avaliador e os resultados. Uma "
                  "operadora de teste de Vikram passou fácil na teoria. Mas seguia deixando passar leituras "
                  "de série com falha. Então fica no nível dois por ora. Quando reavaliar?",
    },
    {
        "key": "p07", "num": 7, "title": "Training Needs & Gaps",
        "points": [("Reassess after absence or changes", "Reavalie após"),
                   ("Need = required level − proven level", "Necessidade é a lacuna"),
                   ("Count qualified people vs positions", "Conte as pessoas qualificadas"),
                   ("Find single points of failure", "Procure bem os pontos únicos")],
        "example": "Vikram's shift needs 4 qualified firmware operators and has 2: a gap of 2.",
        "example_cue": "O turno de Vikram precisa",
        "script": "Reavalie após ausência longa, mudança de processo ou defeitos repetidos. Depois calcule "
                  "sua necessidade de treinamento. Necessidade é a lacuna entre o nível exigido e o "
                  "comprovado. Conte as pessoas qualificadas contra os postos a preencher. O turno de "
                  "Vikram precisa de quatro operadores de firmware qualificados. Ele tem dois. Lacuna de "
                  "dois. Procure bem os pontos únicos de falha, como Bala no foco da lente. Como fechar a "
                  "lacuna?",
    },
    {
        "key": "p08", "num": 8, "title": "Training Methods",
        "points": [("Structured on-the-job training", "treinamento estruturado no posto"),
                   ("Independent assessor checks the result", "Um avaliador independente"),
                   ("Dojo: safe practice off the line", "Um Dojo é"),
                   ("One Point Lessons for key points", "As One Point Lesson reforçam")],
        "example": "Vikram's packing Dojo uses wrong labels and missing accessories on purpose.",
        "example_cue": "O Dojo de embalagem de Vikram",
        "script": "Treine sua equipe com treinamento estruturado no posto de trabalho. O instrutor prepara, "
                  "demonstra no ritmo padrão, e depois o aprendiz pratica com retorno. Um avaliador "
                  "independente confere o resultado. Um Dojo é uma área de treino fora da linha, onde se "
                  "pratica com segurança. O Dojo de embalagem de Vikram usa etiquetas erradas e acessórios "
                  "faltando de propósito. As One Point Lesson reforçam pontos-chave únicos. E lembre de "
                  "ensinar a reação a problemas, não só as etapas normais.",
    },
    {
        "key": "p09", "num": 9, "title": "The 90-Day Training Plan",
        "points": [("Days 1–30: map, define levels, assess", "Nos primeiros trinta dias"),
                   ("Days 31–60: train the critical gaps", "Nos trinta seguintes"),
                   ("Days 61–90: certify backups, scale up", "Nos últimos trinta")],
        "example": "Vikram's first priority: get a second lens focus expert qualified.",
        "example_cue": "A primeira prioridade de Vikram",
        "script": "Todo plano de treinamento precisa de donos, datas e um resultado claro. Eis uma versão "
                  "de noventa dias. Nos primeiros trinta dias, mapeie as habilidades, defina os níveis e "
                  "avalie onde está. Nos trinta seguintes, treine as lacunas críticas e verifique quem sobe "
                  "ao nível três. Nos últimos trinta, certifique reservas e amplie. A primeira prioridade "
                  "de Vikram era óbvia. Qualificar um segundo especialista em foco da lente. E a sua?",
    },
    {
        "key": "p10", "num": 10, "title": "Matrix KPIs",
        "points": [("cobertura de qualificação", "A cobertura de qualificação pergunta"),
                   ("atingimento de habilidades", "O atingimento de habilidades acompanha"),
                   ("taxa de treinamento cruzado", "A taxa de treinamento cruzado conta"),
                   ("qualificações vencidas", "conte as qualificações vencidas")],
        "example": "18 of 24 critical positions covered = 75%. Calculate it per shift.",
        "example_cue": "Vikram tem dezoito",
        "script": "Meça a resiliência real, não horas de treino. A cobertura de qualificação pergunta "
                  "quantos postos exigidos têm alguém qualificado. O atingimento de habilidades acompanha "
                  "as melhorias planejadas verificadas. A taxa de treinamento cruzado conta quem é "
                  "qualificado em duas ou mais tarefas. E conte as qualificações vencidas. Vikram tem "
                  "dezoito de vinte e quatro postos críticos cobertos. Setenta e cinco por cento. Calcule "
                  "por turno, pois uma pessoa não cobre dois postos de uma vez.",
    },
    {
        "key": "p11", "num": 11, "title": "Worked Example: Vikram's Cell",
        "points": [("Asha: board assembly L4", "Asha está no nível quatro"),
                   ("Chitra now joins Bala: lens focus L3", "Chitra agora se juntou"),
                   ("Chitra, Deepa: test L3+", "Chitra e Deepa são"),
                   ("Next priority: another focus backup", "Então, qual a próxima")],
        "example": "Focus + test at once: Bala on focus, Deepa on test. Chitra can't do both.",
        "example_cue": "Então, quem cobre foco",
        "script": "Eis a matriz de Vikram após noventa dias. Asha está no nível quatro em montagem de "
                  "placa. Chitra agora se juntou a Bala no nível três em foco da lente. Chitra e Deepa são "
                  "qualificadas em teste. Então, quem cobre foco e teste ao mesmo tempo? Bala no foco, e "
                  "Deepa no teste. Chitra não pode fazer os dois. Se Bala faltar, Chitra vai para o foco. "
                  "Então, qual a próxima prioridade de treino? Outro reserva em foco da lente.",
    },
    {
        "key": "p12", "num": 12, "title": "Link to Quality & Safety",
        "points": [("Level + authorization + SOP training", "quando três coisas"),
                   ("Each skill tied to its SOP revision", "Ligue cada habilidade"),
                   ("Process change → reassess", "Quando o processo muda"),
                   ("Training never replaces process design", "treinamento nunca substitui")],
        "example": "Vikram's firmware technician was L3 on the old recipe — the new one changed critical "
                   "steps, so he was reassessed.",
        "example_cue": "O técnico de firmware de Vikram",
        "script": "Uma matriz de habilidades protege a qualidade. Alguém só deve trabalhar sozinho numa "
                  "etapa crítica quando três coisas estão em dia. Nível, autorização e treinamento no SOP. "
                  "Ligue cada habilidade à revisão do seu SOP. Quando o processo muda, reavalie. O técnico "
                  "de firmware de Vikram era nível três na receita antiga. A nova mudou etapas críticas, "
                  "então ele foi reavaliado. Lembre: treinamento nunca substitui um bom projeto de "
                  "processo. O software pode ajudar?",
    },
    {
        "key": "p13", "num": 13, "title": "Digital Matrix & Visual Board",
        "points": [("Unique codes for people and skills", "Use códigos únicos"),
                   ("Audit trail of every change", "mantenha uma trilha de auditoria"),
                   ("Reminders for expiring qualifications", "Programe lembretes"),
                   ("No self-approval of critical skills", "Nunca deixe alguém aprovar")],
        "example": "Vikram's dashboard warns him when an authorization is about to expire.",
        "example_cue": "O painel de Vikram o avisa",
        "script": "Sim, se os dados são confiáveis. Uma matriz digital liga avaliações, revisões de SOP e "
                  "planos de turno. Use códigos únicos para pessoas e habilidades e mantenha uma trilha de "
                  "auditoria de cada mudança. Programe lembretes para qualificações a vencer. Nunca deixe "
                  "alguém aprovar a própria habilidade crítica. O painel de Vikram o avisa quando uma "
                  "autorização vai vencer. Uma pergunta de auditoria. Você mostra a evidência por trás de "
                  "qualquer nível três?",
    },
    {
        "key": "p14", "num": 14, "title": "Governance & Review",
        "points": [("Daily: qualified staffing at start-up", "Todo dia"),
                   ("Weekly: gaps, cross-training, overdue", "Toda semana"),
                   ("Monthly: coverage, people leaving", "Todo mês"),
                   ("Quarterly: assessor consistency", "Todo trimestre")],
        "example": "Seniority and attendance don't equal qualification.",
        "example_cue": "Tempo de casa e presença",
        "script": "Mantenha a matriz viva com um ritmo fixo de revisão. Todo dia, verifique se os postos "
                  "críticos têm gente qualificada na partida. Toda semana, revise lacunas, treinamento "
                  "cruzado e avaliações atrasadas. Todo mês, veja a cobertura e o risco de saídas. Todo "
                  "trimestre, confira se os avaliadores são consistentes. E atualize os níveis quando a "
                  "capacidade muda de verdade, não pelo calendário. Tempo de casa e presença não são "
                  "qualificação. Pronto para montar a sua?",
    },
    {
        "key": "p15", "num": 15, "title": "Templates & Audit",
        "points": [("Matrix: skill, SOP rev, level, expiry", "A matriz traz"),
                   ("Assessment form: theory, cycles, safety", "O formulário de avaliação"),
                   ("A training plan for each gap", "Cada lacuna ganha"),
                   ("Audit cells against real work", "Depois audite")],
        "example": "Another supervisor should see who is qualified today, at a glance.",
        "example_cue": "Outro supervisor deve ver",
        "script": "Use um modelo controlado para a matriz. A matriz traz pessoa, habilidade, revisão do "
                  "SOP, nível, data de avaliação e validade. O formulário de avaliação registra teoria, "
                  "ciclos observados, checagem de segurança e resultado. Cada lacuna ganha um plano de "
                  "treino. Depois audite. Escolha algumas células e confira a evidência com o trabalho real "
                  "na fábrica. Outro supervisor deve ver de relance quem é qualificado hoje. É um sistema "
                  "de controle vivo, não enfeite.",
    },
]

# The picture beside each page's boxes (same layout as the English lesson).
VISUALS = {
    "p01": {"type": "icons", "items": [
        {"label": "Who does which job", "icon": "person"}, {"label": "Proven level", "icon": "check"},
        {"label": "The gaps", "icon": "warning", "tone": "bad"},
        {"label": "Not attendance", "icon": "cross", "tone": "bad"}]},
    "p02": {"type": "icons", "items": [
        {"label": "Staffing, absences", "icon": "calendar"},
        {"label": "Competence on critical steps", "icon": "shield"},
        {"label": "A path to grow", "icon": "chartUp", "tone": "good"}]},
    "p03": {"type": "matrix", "cols": ["Lens", "Fasten", "Test", "Pack"], "note": "Illustration: each cell is a proven level", "items": [
        {"label": "Person A", "cells": [3, 4, 2, None], "with": 0},
        {"label": "Person B", "cells": [1, 3, 3, 2], "with": 1},
        {"label": "Person C", "cells": [None, 2, 4, 3], "with": 2}]},
    "p04": {"type": "steps", "items": [
        {"label": "Not trained", "sub": "L0"}, {"label": "Understands", "sub": "L1"},
        {"label": "Supervised", "sub": "L2"}, {"label": "Works alone", "sub": "L3"},
        {"label": "Trains others", "sub": "L4"}]},
    "p05": {"type": "flow", "items": [
        {"label": "Map every step + SOP", "icon": "clipboard"},
        {"label": "Flag safety, quality, customer", "icon": "warning"},
        {"label": "Rate impact, difficulty, backups", "icon": "scale"},
        {"label": "Minimum qualified per shift", "icon": "person", "tone": "good"}],
        "then": {"type": "icons", "with": "example", "items": [
            {"label": "Lens focus", "sub": "Highest risk", "icon": "camera", "tone": "bad", "with": "example"},
            {"label": "Firmware flashing", "sub": "Highest risk", "icon": "chip", "tone": "bad", "with": "example"},
            {"label": "Carton handling", "sub": "Lower", "icon": "box", "with": "example"}]}},
    "p06": {"type": "icons", "items": [
        {"label": "Brief theory check", "icon": "clipboard", "with": 0},
        {"label": "Real cycles + one abnormal", "icon": "search", "with": 1},
        {"label": "Date, assessor, result", "icon": "calendar", "with": 2}],
        "then": {"type": "flow", "with": "example", "items": [
            {"label": "Theory: passed", "icon": "clipboard", "tone": "good", "with": "example"},
            {"label": "Real work: missed failed scans", "icon": "search", "tone": "bad", "with": "example"},
            {"label": "She stays at level 2", "icon": "person", "with": "example"}]}},
    "p07": {"type": "icons", "items": [
        {"label": "Reassess after changes", "icon": "sequence", "with": 0},
        {"label": "Need = required − proven", "icon": "count", "with": 1}],
        "then": {"type": "bars", "label": "", "note": "A gap of 2", "unit": "qualified firmware operators per shift", "with": "example", "items": [
            {"label": "Needed", "value": 4, "with": "example"},
            {"label": "Have", "value": 2, "tone": "bad", "with": "example"}]}},
    "p08": {"type": "icons", "items": [
        {"label": "On-the-job training", "icon": "person"}, {"label": "Independent assessor", "icon": "shield"},
        {"label": "Dojo", "sub": "Safe practice off the line", "icon": "tray"}, {"label": "One Point Lesson", "icon": "clipboard"}]},
    "p09": {"type": "timeline", "items": [
        {"label": "Map skills, define levels, assess", "sub": "Days 1–30", "icon": "clipboard"},
        {"label": "Train the critical gaps", "sub": "31–60", "icon": "person"},
        {"label": "Certify backups, scale up", "sub": "61–90", "icon": "check"}]},
    "p10": {"type": "icons", "items": [
        {"label": "Qualification coverage", "icon": "count"}, {"label": "Skill attainment", "icon": "chartUp"},
        {"label": "Cross-training rate", "icon": "sequence"}, {"label": "Expired qualifications", "icon": "clock", "tone": "bad"}],
        "then": {"type": "stat", "value": 75, "suffix": "%", "icon": "person", "label": "of critical positions covered",
                 "unit": "18 of 24: calculate it per shift", "with": "example"}},
    "p11": {"type": "matrix", "cols": ["Board", "Focus", "Test"], "note": "After 90 days. Focus + test at once: Bala and Deepa. Next: another focus backup.", "items": [
        {"label": "Asha", "cells": [4, None, None], "with": 0},
        {"label": "Bala", "cells": [None, 3, None], "with": 1},
        {"label": "Chitra", "cells": [None, 3, 3], "with": 1},
        {"label": "Deepa", "cells": [None, None, 3], "with": 2}]},
    "p12": {"type": "icons", "items": [
        {"label": "Level", "icon": "person", "with": 0}, {"label": "Authorization", "icon": "key", "with": 0},
        {"label": "SOP training", "icon": "clipboard", "with": 0},
        {"label": "Process change: reassess", "icon": "sequence", "with": 2}]},
    "p13": {"type": "icons", "items": [
        {"label": "Unique codes", "icon": "barcode"}, {"label": "Audit trail", "icon": "sequence"},
        {"label": "Expiry reminders", "icon": "clock"}, {"label": "No self-approval", "icon": "cross", "tone": "bad"}]},
    "p14": {"type": "timeline", "items": [
        {"label": "Qualified staffing at start-up", "sub": "Daily", "icon": "person"},
        {"label": "Gaps, cross-training, overdue", "sub": "Weekly", "icon": "calendar"},
        {"label": "Coverage, people leaving", "sub": "Monthly", "icon": "chartUp"},
        {"label": "Assessor consistency", "sub": "Quarterly", "icon": "scale"}]},
    "p15": {"type": "doc", "items": [
        {"label": "Skill matrix · Cell 2 · Rev C", "icon": "label", "with": 0},
        {"label": "Skill · SOP rev · level · expiry", "icon": "clipboard", "with": 0},
        {"label": "Assessment: theory, cycles, safety", "icon": "test", "with": 1},
        {"label": "A training plan for each gap", "icon": "calendar", "with": 2},
        {"label": "Audited against real work", "icon": "search", "with": 3}]},
}
for _p in PAGES:
    _p["visual"] = VISUALS[_p["key"]]

# Two quick-check quizzes. `after` = page key this quiz follows in the timeline.
QUIZZES = [
    {
        "key": "quiz1", "num": 1, "after": "p07",
        "question": "An operator has finished the training course but hasn't been assessed yet. Can they be "
                    "counted as L3?",
        "options": ["Yes — the course is complete", "No — L3 needs demonstrated, assessed performance",
                    "Yes, if they've worked there a long time"],
        "correct": 1,
        "explanation": "Attendance and seniority aren't competence. Level 3 means independent performance proven "
                       "by an assessment with evidence.",
        "q_script": "Teste rápido. Um operador terminou o curso de treinamento, mas ainda não foi avaliado. "
                    "Ele pode contar como nível três? Pense alguns segundos.",
        "a_script": "Não. O nível três exige desempenho avaliado e comprovado. Fazer um curso não é o mesmo "
                    "que estar qualificado.",
    },
    {
        "key": "quiz2", "num": 2, "after": "p15",
        "question": "Only one person on the shift is qualified on lens focus, and output depends on it. What "
                    "should the cell leader do FIRST?",
        "options": ["Train everyone on every skill", "Qualify a backup for lens focus as the top priority",
                    "Ask the expert never to take leave", "Train low-risk skills first because they're quicker"],
        "correct": 1,
        "explanation": "A single-point dependency on a critical skill is the biggest risk. Prioritize qualifying "
                       "a backup there, then widen cross-training.",
        "q_script": "Mais uma, agora um cenário. Só uma pessoa no turno é qualificada em foco da lente, e a "
                    "célula inteira depende disso. O que o líder de célula deve fazer primeiro? Pense um "
                    "pouco.",
        "a_script": "Qualifique antes um reserva no foco da lente. Um só especialista em habilidade crítica é "
                    "o maior risco. Depois, amplie o treino cruzado.",
    },
]


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
