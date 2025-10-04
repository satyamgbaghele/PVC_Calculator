import streamlit as st


def compute_values(PVC, PE, PVDC, weight_kg, single_roll_weight, jumbo_width):
    # Validate inputs
    if PVC <= 0:
        raise ValueError("PVC must be greater than 0")
    if jumbo_width <= 0:
        raise ValueError("Jumbo width must be greater than 0")

    PVC_GSM = (PVC * 1.35) / 1000
    Total_GSM = (PVC * 1.35 + PE * 0.92 + PVDC * 1) / 1000
    if Total_GSM == 0:
        raise ValueError("Total GSM computed as zero, check inputs")

    extra_wastage = weight_kg + (weight_kg * 0.05)
    PVC_required = (extra_wastage / Total_GSM) * PVC_GSM

    if PVC == 0 or jumbo_width == 0:
        raise ValueError("PVC and jumbo width must be non-zero")
    jumbo_length = ((single_roll_weight / (PVC / 1000)) / (jumbo_width / 1000)) / 1.35

    return {
        'PVC_GSM': round(PVC_GSM, 4),
        'Total_GSM': round(Total_GSM, 4),
        'extra_wastage': round(extra_wastage, 4),
        'PVC_required': round(PVC_required, 4),
        'jumbo_length': round(jumbo_length, 4),
    }


def main():
    st.set_page_config(page_title='PVC Production Calculator', layout='centered')
    st.markdown("""
    <style>
    .big-title { font-size:30px; color:#60a5fa; font-weight:700; }
    .muted { color: #9aa4b2 }
    .card { background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01)); padding:18px; border-radius:10px }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="big-title">PVC Production Calculator</div>', unsafe_allow_html=True)
    st.markdown('<div class="muted">Interactive calculator to estimate PVC, GSM and jumbo roll length.</div>', unsafe_allow_html=True)
    st.write('')

    with st.form('calc_form'):
        col1, col2 = st.columns(2)
        with col1:
            PVC = st.number_input('PVC (g/m2)', min_value=0.0, value=600.0, step=0.1)
            PE = st.number_input('PE (g/m2)', min_value=0.0, value=20.0, step=0.1)
            PVDC = st.number_input('PVDC (g/m2)', min_value=0.0, value=5.0, step=0.1)
        with col2:
            weight_kg = st.number_input('Job Weight (kg)', min_value=0.0, value=100.0, step=0.1)
            single_roll_weight = st.number_input('Single Roll Weight (kg)', min_value=0.0, value=5.0, step=0.1)
            jumbo_width = st.number_input('Jumbo Width (mm)', min_value=0.0, value=1200.0, step=1.0)

        submitted = st.form_submit_button('Calculate')

    if submitted:
        try:
            results = compute_values(PVC, PE, PVDC, weight_kg, single_roll_weight, jumbo_width)
            st.success('Calculation successful')
            st.subheader('Results')
            st.write('PVC GSM:', results['PVC_GSM'])
            st.write('Total GSM:', results['Total_GSM'])
            st.write('Extra Wastage (kg):', results['extra_wastage'])
            st.write('PVC Required (kg):', results['PVC_required'])
            st.write('Jumbo Length (m):', results['jumbo_length'])
        except Exception as exc:
            st.error(str(exc))


if __name__ == '__main__':
    main()
