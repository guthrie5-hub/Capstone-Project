"""Streamlit interface for the integrated finance decision and guarded GenAI check."""
import json
import streamlit as st

from genai_component import build_prompt, call_genai, validate_output
from integrated import calculate_case

st.set_page_config(page_title='Capstone Finance Decision System', layout='wide')
st.title('Capstone Finance Decision System')
st.caption('AI announcement: Codex assisted with development; this app can use Purdue GenAI Studio for the filing-language check. The analysis and decision remain yours. Education, not investment advice.')

st.warning('Historical research snapshot only. This app does not authorize trades or establish post-overlay return, risk, total ADBE exposure, or mandate compliance.')

with st.sidebar:
    st.header('Scenario')
    wacc_percent = st.slider('Adobe WACC (%)', min_value=8.0, max_value=15.0, value=10.0, step=0.25)
    st.caption('Changing WACC changes the issuer valuation and the candidate screen. The ETF return/risk estimate remains a separate historical estimate.')

try:
    case = calculate_case(wacc_percent / 100)
except (ValueError, OSError) as exc:
    st.error(f'Could not calculate the historical base case: {exc}')
    st.stop()

valuation = case['valuation']
base = case['base']
gate = case['gate']

st.subheader('Historical model outputs')
c1, c2, c3, c4 = st.columns(4)
c1.metric('Adobe value', f"${valuation['per_share']:.2f}/share")
c2.metric('Saved ADBE close', f"${case['price']:.2f}/share", 'Sep 24, 2026')
c3.metric('Valuation margin', f"{gate['margin']:.2%}", f"Assumed gate: {0.20:.0%}")
c4.metric('ETF-only base return', f"{base['return']:.2%}", 'historical gross estimate')

base_weights = {name: f'{value:.0%}' for name, value in base['weights'].items()}
st.write('**ETF-only mix (VTI / VXUS / BND / SGOV):** ' + ' / '.join(base_weights.get(s, '0%') for s in ('VTI', 'VXUS', 'BND', 'SGOV')))
st.write(f"Estimated annual volatility: **{base['volatility']:.2%}** · Illustrative cost stress: **{base['return'] - 0.002:.2%}** after assumed 0.20 percentage-point cost.")

st.subheader('Generative-AI filing-language check')
st.write('The model needs semantic interpretation of filing language to distinguish GAAP from non-GAAP guidance. The AI output is guarded by a JSON schema check and an exact-quote check against the supplied excerpt. A person must still verify the source and classification.')

default_excerpt = ('Targets assume non-GAAP operating margin of ~45.0%, GAAP tax rate of ~22.5%, '
                   'non-GAAP tax rate of ~18.0% and diluted share count of ~400 million for FY2026.')
source_title = st.text_input('Source title', 'Adobe Q3 FY2026 earnings release — Financial Targets')
source_date = st.text_input('Source date', 'September 10, 2026')
source_url = st.text_input('Source URL', 'https://www.sec.gov/Archives/edgar/data/796343/000079634326000147/adbeex991q326.htm')
assumption = st.text_input('Model assumption to check', 'Adobe FY2026 GAAP operating margin is 35% as management guidance')
excerpt = st.text_area('Paste a public filing excerpt', default_excerpt, height=120)
prompt = build_prompt(source_title, source_date, source_url, assumption, excerpt)
if st.session_state.get('ai_prompt') and st.session_state['ai_prompt'] != prompt:
    st.session_state.pop('ai_result', None)
    st.session_state.pop('human_source_check', None)
    st.session_state.pop('ai_prompt', None)
    st.session_state.pop('raw_ai_output', None)
    st.session_state.pop('ai_raw_validated', None)
    st.session_state.pop('manual_response', None)
    st.warning('Source inputs changed. The previous AI result and human confirmation were cleared; run or validate the check again.')

with st.expander('Exact prompt sent to the model'):
    st.code(prompt, language='text')

mode = st.radio('AI route', ['Purdue GenAI Studio API', 'Manual AI output (if API unavailable)'], horizontal=True)
if st.session_state.get('ai_route') and st.session_state['ai_route'] != mode:
    st.session_state.pop('ai_result', None)
    st.session_state.pop('human_source_check', None)
    st.session_state.pop('ai_prompt', None)
    st.session_state.pop('raw_ai_output', None)
    st.session_state.pop('ai_raw_validated', None)
    st.session_state.pop('manual_response', None)
    st.warning('AI route changed. Run or validate a result through the selected route before proceeding.')
if mode == 'Purdue GenAI Studio API':
    model_id = st.text_input('GenAI Studio model ID', 'gpt-oss:120b')
    api_key = st.text_input('Purdue GenAI Studio API key', type='password', help='Held only in this page session; never save it in the repository.')
    if st.button('Run AI source check', type='primary'):
        try:
            raw_output, returned_model = call_genai(prompt, api_key=api_key or None, model=model_id)
            st.session_state['raw_ai_output'] = raw_output
            st.session_state['ai_model'] = returned_model
            st.session_state['ai_prompt'] = prompt
            st.session_state['ai_model_requested'] = model_id
            st.session_state['ai_route'] = mode
            st.session_state['ai_raw_validated'] = raw_output
            st.rerun()
        except Exception as exc:
            error_message = str(exc).rstrip('.')
            st.error(f'GenAI Studio request failed: {error_message}. You may use the manual route and preserve the exact prompt, pasted response, and validation.')
    raw_output = st.session_state.get('raw_ai_output', '')
    if raw_output:
        st.markdown('**Returned AI text**')
        st.code(raw_output, language='json')
else:
    manual_model = st.text_input('AI model/provider used', help='Record the actual tool/model and version for the validation record.')
    raw_output = st.text_area('Paste the exact AI response as JSON', key='manual_response', height=130)
    if (st.session_state.get('ai_route') == mode and
            (st.session_state.get('ai_raw_validated') != raw_output or
             st.session_state.get('ai_model_requested') != (manual_model.strip() or 'Model/provider not recorded'))):
        st.session_state.pop('ai_result', None)
        st.session_state.pop('human_source_check', None)
    if st.button('Validate pasted AI output', type='primary'):
        if not manual_model.strip():
            st.error('Record the AI model/provider before validating the pasted response.')
        else:
            try:
                result = validate_output(raw_output, excerpt)
                st.session_state['ai_result'] = result
                st.session_state['ai_model'] = manual_model.strip()
                st.session_state['ai_prompt'] = prompt
                st.session_state['ai_model_requested'] = manual_model.strip()
                st.session_state['ai_route'] = mode
                st.session_state['ai_raw_validated'] = raw_output
            except (ValueError, json.JSONDecodeError) as exc:
                st.error(f'AI output rejected by guard: {exc}')

if (mode == 'Purdue GenAI Studio API' and st.session_state.get('raw_ai_output')
        and st.session_state.get('ai_model_requested') == model_id
        and st.session_state.get('ai_prompt') == prompt):
    try:
        result = validate_output(st.session_state['raw_ai_output'], excerpt)
        st.session_state['ai_result'] = result
        st.session_state['ai_raw_validated'] = st.session_state['raw_ai_output']
    except (ValueError, json.JSONDecodeError) as exc:
        st.session_state.pop('ai_result', None)
        st.session_state.pop('human_source_check', None)
        st.error(f'AI output rejected by guard: {exc}')

if (mode == 'Purdue GenAI Studio API' and st.session_state.get('ai_model_requested')
        and st.session_state['ai_model_requested'] != model_id):
    st.session_state.pop('ai_result', None)
    st.session_state.pop('human_source_check', None)

result = st.session_state.get('ai_result')
if result:
    st.markdown(f"**AI status:** `{result['status']}` · **Model:** `{st.session_state.get('ai_model', 'unrecorded')}`")
    st.write(f"**Claim:** {result['claim']}")
    st.write(f"**Quoted evidence:** “{result['quote']}”")
    st.write(f"**AI reason:** {result['reason']}")
    human_checked = st.checkbox('I checked the quoted text and classification against the cited public filing.', key='human_source_check')
    candidate_allowed = result['status'] == 'supported' and human_checked
else:
    candidate_allowed = False
    st.info('No validated AI result is available. The app blocks the direct ADBE candidate pending a source check.')

if candidate_allowed and gate['eligible']:
    st.success(f"Source check passed human review and the valuation gate passes. Illustrative ADBE paper candidate: {gate['adobe_weight']:.0%}; this is not a trade or a mandate-compliance conclusion.")
else:
    st.error('Direct ADBE paper candidate blocked. The source claim is not confirmed as supported, the person has not confirmed the check, or the valuation gate fails.')

st.subheader('Portfolio and system disposition')
effective_adbe_weight = gate['adobe_weight'] if candidate_allowed and gate['eligible'] else 0.0
effective_weights = dict(base['weights'])
effective_weights['VTI'] -= effective_adbe_weight
effective_weights['ADBE'] = effective_adbe_weight
st.write('**ETF-only base mix (VTI / VXUS / BND / SGOV):** ' + ' / '.join(f"{base['weights'][s]:.0%}" for s in ('VTI', 'VXUS', 'BND', 'SGOV')))
st.write('**Evidence-gated paper display (VTI / VXUS / BND / SGOV / ADBE):** ' + ' / '.join(f"{effective_weights[s]:.0%}" for s in ('VTI', 'VXUS', 'BND', 'SGOV', 'ADBE')))
st.write('**Committee action:** defer funded investment; permit zero-capital research; revise before decision use. The AI evidence gate can block a paper candidate, but cannot establish expected returns, covariance, look-through exposure, costs, or suitability.')
st.caption('As-of boundary: Adobe saved close Sep 24, 2026; ETF monthly adjusted prices through Sep 2026, downloaded Oct 22, 2026. Historical research only.')
