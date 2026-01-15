# Citations & Data Sources

## Primary Data Source: NHANES (2013-2014)

### Full Citation
National Center for Health Statistics. (2016). National Health and Nutrition Examination Survey Data (2013-2014). Centers for Disease Control and Prevention, National Center for Health Statistics. Retrieved from https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/

### BibTeX Format
```bibtex
@dataset{nhanes_2013_2014,
  author = {{Centers for Disease Control and Prevention, National Center for Health Statistics}},
  title = {National Health and Nutrition Examination Survey Data (2013-2014)},
  year = {2016},
  url = {https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/}
}
```

### APA Format
National Center for Health Statistics. (2016). National Health and Nutrition Examination Survey Data (2013-2014). Centers for Disease Control and Prevention, National Center for Health Statistics. https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/

### MLA Format
National Center for Health Statistics. "National Health and Nutrition Examination Survey Data (2013-2014)." Centers for Disease Control and Prevention, 2016, https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/.

### Chicago Format
National Center for Health Statistics. National Health and Nutrition Examination Survey Data (2013-2014). Centers for Disease Control and Prevention, 2016. https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/.

## About NHANES

### Purpose
The National Health and Nutrition Examination Survey (NHANES) is a program of studies conducted by the National Center for Health Statistics (NCHS), a division of the CDC. NHANES assesses the health and nutritional status of the U.S. population through interviews and physical examinations.

### Survey Design
- **Years Covered**: Continuous survey with 2-year cycles
- **Sample Size**: Approximately 5,000 persons each year
- **Sample Design**: Complex, stratified, multistage probability sample
- **Participation**: Non-institutionalized U.S. civilian population

### Key Components
1. **In-home Interview**: Demographic, socioeconomic, dietary, and health-related questions
2. **Mobile Examination Center (MEC)**: Physical measurements and lab tests
3. **Laboratory Analysis**: Blood and urine tests for various health markers

### Variables in Our Dataset (2013-2014)
- Demographic information (age, sex, race/ethnicity)
- Anthropometric measurements (height, weight, waist circumference)
- Blood pressure readings
- Laboratory results (HbA1C, HDL cholesterol, triglycerides)
- Medical history (hypertension, smoking)
- Socioeconomic indicators (poverty level)

## Application Citation

If you use this Diabetes Risk Prediction application in your work, research, or publications, please cite:

### Suggested Citation
Diabetes Risk Prediction Application. Built using NHANES (2013-2014) data. Machine Learning model: Random Forest Classifier. Available at: https://github.com/[username]/diabetes-prediction-app

## Software & Libraries Used

### Core Libraries
- **Streamlit**: Web app framework
- **scikit-learn**: Machine learning algorithms
- **pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing

### For Complete Software Citations
```bibtex
@software{streamlit,
  author = {Streamlit},
  title = {Streamlit: The fastest way to build and share data apps},
  url = {https://streamlit.io},
  year = {2023}
}

@article{scikit-learn,
  title={Scikit-learn: Machine learning in Python},
  author={Pedregosa, F. and others},
  journal={Journal of Machine Learning Research},
  volume={12},
  pages={2825--2830},
  year={2011}
}

@software{pandas,
  author = {{The Pandas Development Team}},
  title = {pandas-dev/pandas: Pandas},
  url = {https://github.com/pandas-dev/pandas}
}

@article{numpy,
  title={Array programming with NumPy},
  author={Harris, C. R. and others},
  journal={Nature},
  volume={585},
  number={7825},
  pages={357--362},
  year={2020}
}
```

## Using This Data for Research

### Important Considerations
1. **Complex Survey Design**: NHANES uses a complex multistage sampling design. Statistical analyses should account for survey design weights
2. **Missing Data**: The original NHANES data may have missing values that were handled during preprocessing
3. **Representativeness**: The sample is designed to be representative of the U.S. non-institutionalized civilian population
4. **Privacy**: All NHANES data are publicly available and have been de-identified

### Data Access
- **Original Source**: https://www.cdc.gov/nchs/nhanes/
- **Kaggle Version**: https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/
- **Documentation**: https://www.cdc.gov/nchs/nhanes/nhanes2013-2014/

## Responsible Use

When using NHANES data or this application:
- **Acknowledge the Data Source**: Always cite the original NHANES survey
- **Understand Limitations**: This is a machine learning model, not a medical diagnostic tool
- **Medical Disclaimer**: Results should not replace professional medical advice
- **Ethical Use**: Use the application and data responsibly and ethically

## Questions & Support

For questions about:
- **NHANES Dataset**: Visit https://www.cdc.gov/nchs/nhanes/
- **This Application**: See README.md or open an issue on GitHub
- **Kaggle Dataset**: Check the Kaggle dataset page: https://www.kaggle.com/datasets/cdc/national-health-and-nutrition-examination-survey/

---

**Last Updated**: January 2026
