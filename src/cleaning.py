"""
Shared cleaning helpers

Used by every per-wave notebook (02a_clean_2014, 02b_clean_2016, 02c_clean_2017_2021), so all
waves end up with the same labels: Gender, 3rd answer, scores, condition groups.

In a notebook (notebooks/ is one level below src/):
    import sys; sys.path.append("../src")
    from cleaning import AGE_MIN, AGE_MAX, group_gender, UNSURE_MAP, ORDER_EMP, ...

Decisions (which spelling goes where) live here; the notebooks only check that
every value in their wave is covered.
"""

import pandas as pd

AGE_MIN, AGE_MAX = 14, 100

# ---------------------------------------------------------------- Gender
# Lower-cased and stripped before lookup. For a new wave, first print the values that
# are not in any set and decide where each one goes; group_gender raises an error
# for a value that is not listed.
MALE = {
    # 2014
    "male", "m", "make", "cis male", "man", "maile", "mal", "male (cis)",
    "msle", "mail", "malr", "cis man",
    "ostensibly male, unsure what that really means",
    # 2016
    "male.", "m|", "dude", "cisdude", "sex is male",
    "i'm a man why didn't you make this a drop down question. you should of asked sex? and i would of answered yes please. seriously how much text can this take?",
    # 2017-2021 (follows the yearly notebooks)
    "cis-male", "cisgender male", "masculine", "cis hetero male", "male, cis", "ostensibly male",
    "male, born with xy chromosoms", "malel", "swm", 'let\'s keep it simple and say "male"',
    "identify as male", "cishet male", "masculino", "male/he/him", "homem cis", "cis-het male",
    "male (hey this is the tech industry you're talking about)",
}
FEMALE = {
    # 2014
    "female", "f", "woman", "femake", "cis-female/femme", "female (cis)",
    "cis female", "femail",
    # 2016
    "i identify as female.", "female/woman", "cisgender female", "cis-woman",
    "fem", "female (props for making this a freeform field, though)",
    "afab", "female assigned at birth",
    # my choice: "afab" and "female assigned at birth" counted as female (2 answers). 2016 data
    # This is an assumption; the answers don't state current gender identity.
    # 2017-2021 (follows the yearly notebooks)
    "female (cisgender)", "cis-female", "cis woman", "femalw", "my sex is female.", "f, cisgender",
    "i identify as female", "*shrug emoji* (f)", "cisgendered woman", "female-identified",
    "femmina", "femile", "female, she/her",
}
OTHER = {
    # 2014 ("nah" and "all" are counted as other, my decision in 02a)
    "agender", "all", "androgyne", "enby", "female (trans)", "fluid", "genderqueer",
    "guy (-ish) ^_^", "male leaning androgynous", "male-ish", "nah", "neuter", "non-binary",
    "queer", "queer/she/they", "something kinda male?", "trans woman", "trans-female",
    # 2016: non-binary, queer or similar
    "nonbinary", "genderfluid", "androgynous", "bigender", "genderflux demi-girl",
    "genderqueer woman", "male/genderqueer", "nb masculine",
    # 2016: trans
    "transgender woman", "male (trans, ftm)", "mtf", "transitioned, m2f", "other/transfeminine",
    # 2016: unclear ("fm" - female/femme/etc.?)
    "fm", "female-bodied; no feelings about gender", "female or multi-gender femme",
    "genderfluid (born female)", "male 9:1 female, roughly", "other",
    # 2017-2021: non-binary, queer or similar
    "non binary", "nb", "agender/genderfluid", "genderqueer demigirl", "genderqueer/non-binary",
    "uhhhhhhhhh fem genderqueer?", "female/gender non-binary.", "demiguy", "nonbinary/femme",
    "trans non-binary/genderfluid", "non-binary and gender fluid", "afab non-binary",
    "non-binary/agender", "gender non-conforming woman", "questioning",
    # 2017-2021: trans
    "trans man", "trans female", "transgender", "transfeminine", "agender trans woman",
    # 2017-2021: unclear, check these
    "male/androgynous", "female-ish", "mostly male", "male (or female, or both)",
    "woman-identified", "she/her/they/them",
}
UNUSABLE = {  # no usable answer -> NaN
    "a little about you", "p",
    # 2016
    "n/a", "none of your business", "human", "unicorn", "",
    # 2017-2021 (follows the yearly notebooks)
    "none", "god king of the valajar", "sometimes", "contextual", r"\-", "i have a penis", "rr",
    "43", "i am a wookie", "b",
}

# a spelling must belong to only one group
_all = [MALE, FEMALE, OTHER, UNUSABLE]
assert sum(len(s) for s in _all) == len(set().union(*_all)), "a spelling is in two gender groups"


def group_gender(answer):
    """'male' / 'female' / 'other' / None (missing or unusable); an unlisted answer raises an error."""
    if not isinstance(answer, str):
        return None
    g = answer.strip().lower()
    if g in MALE:     return "male"
    if g in FEMALE:   return "female"
    if g in OTHER:    return "other"
    if g in UNUSABLE: return None
    raise ValueError(f"unmapped gender: {g!r}")


# ---------------------------------------------------------------- Unsure
UNSURE_MAP = {
    "Don't know": "Unsure", "I don't know": "Unsure",
    "Not sure": "Unsure", "I am not sure": "Unsure", "I'm not sure": "Unsure",
    "Maybe": "Unsure", "Maybe/Not sure": "Unsure",
}


# -------------------------------------------------------------- Ordering
# position in the list = score (0, 1, 2...)
ORDER_EMP = ["1-5", "6-25", "26-100", "100-500", "500-1000", "More than 1000"]
ORDER_WORK = ["Never", "Rarely", "Sometimes", "Often"]
# 2014 has no "Neither"; from 2017 the last step is called "Difficult"
ORDER_LEAVE = ["Very easy", "Somewhat easy", "Neither easy nor difficult", "Somewhat difficult", "Very difficult"]
ORDER_REMOTE = ["Never", "Sometimes", "Always"]
ORDER_KNOW_RESOURCES = ["No, I don't know any", "I know some", "Yes, I know several"]
ORDER_PCT_AFFECTED = ["1-25%", "26-50%", "51-75%", "76-100%"]
ORDER_OPENNESS = ["Not open at all", "Somewhat not open", "Neutral", "Somewhat open", "Very open"]
ORDER_CAREER_HURT = ["No, it has not", "No, I don't think it would", "Unsure",
                     "Yes, I think it would", "Yes, it has"]
ORDER_VIEW_NEGATIVELY = ["No, they do not", "No, I don't think they would", "Unsure",
                         "Yes, I think they would", "Yes, they do"]
ORDER_PREV_BENEFITS = ["No, none did", "Some did", "Yes, they all did"]
ORDER_HOW_MANY = ["None did", "Some did", "Yes, they all did"]
ORDER_OF_THEM = ["None of them", "Some of them", "Yes, all of them"]
ORDER_AT_EMP = ["No, at none of my previous employers", "Some of my previous employers",
                "Yes, at all of my previous employers"]
ORDER_PREV_ANONYMITY = ["No", "Sometimes", "Yes, always"]

# answers that are allowed but are not a step on the scale (their score stays blank)
OFF_SCALE = {"Unsure", "Not applicable", "Not applicable to me (I do not have a mental illness)"}


def add_scores(df, ordinal, same_score=None):
    """Add a <column>_score column for every column in `ordinal` ({column: order list}).

    same_score: {answer: other answer} - give an answer the score of another one,
    e.g. {"Difficult": "Very difficult"}. An answer that is neither on the scale nor in
    OFF_SCALE raises an error.
    """
    same_score = same_score or {}
    for col, order in ordinal.items():
        score = {answer: i for i, answer in enumerate(order)}
        score.update({answer: score[target] for answer, target in same_score.items() if target in score})
        unexpected = set(df[col].dropna()) - set(score) - OFF_SCALE
        assert not unexpected, (col, unexpected)
        df[col + "_score"] = df[col].map(score)
    return df


# ------------------------------------------------------------ Conditions
# The 12 fixed options of the survey plus the typed-in answers (one answer may be in two groups).
# "other" = the remaining typed-in answers, not necessarily a disorder.
MOOD_AND_ANXIETY = {
    "post-partum / anxiety",
    "I haven't been formally diagnosed, so I felt uncomfortable answering, but Social Anxiety and Depression.",
    "Depression, Anxiety, Developmental Trauma",
}
CONDITIONS = {
    "mood": {
        "Mood Disorder (Depression, Bipolar Disorder, etc)",
        # 2016
        "Depression", "Seasonal Affective Disorder",
        # 2017-2021
        "Bipolar", "Cyclothymia", "Seasonal Affect Disorder", "Major Depressive Disorder",
    } | MOOD_AND_ANXIETY,
    "anxiety": {
        "Anxiety Disorder (Generalized, Social, Phobia, etc)",
        # 2017-2021
        "Panic Disorder", "Panic disorder",
    } | MOOD_AND_ANXIETY,
    "adhd": {
        "Attention Deficit Hyperactivity Disorder",
        # 2016
        "ADD (w/o Hyperactivity)", "Attention Deficit Disorder",
        "attention deficit disorder (but not the hyperactive version)",
        """MCD (when it was diagnosed, the ultra-mega "disorder" ADHD didn't exist yet)""",
        # 2017-2021
        "ADD", "ADHD", "Attention Deficit Disorder (Non-Hyperactive)",
    },
    "ptsd": {
        "Post-traumatic Stress Disorder",
        # 2016
        "posttraumatic stress disourder", "PTSD (undiagnosed)",
    },
    "ocd": {"Obsessive-Compulsive Disorder"},
    "stress_response": {
        "Stress Response Syndromes",
        # 2017-2021
        "Adjustment disorder",
    },
    "personality": {
        "Personality Disorder (Borderline, Antisocial, Paranoid, etc)",
        # 2016
        "Schizotypal Personality Disorder",
    },
    "substance_use": {"Substance Use Disorder"},
    "addictive": {
        "Addictive Disorder",
        # 2016
        "Sexual addiction",
    },
    "eating": {"Eating Disorder (Anorexia, Bulimia, etc)"},
    "dissociative": {
        "Dissociative Disorder",
        # 2016
        "Depersonalisation", "depersonalization disorder",
    },
    "psychotic": {"Psychotic Disorder (Schizophrenia, Schizoaffective, etc)"},
    "autism_spectrum": {
        # 2016
        "Autism", "Autism (Asperger's)", "Autism Spectrum Disorder", "Autism spectrum disorder",
        "autism spectrum disorder", "Asperger's", "Aspergers", "Asperger Syndrome", "Asperges",
        "PDD-NOS", "PDD-NOS (see above)", "Pervasive Developmental Disorder (Not Otherwise Specified)",
        """Autism - while not a "mental illness", still greatly affects how I handle anxiety""",
        # 2017-2021
        "Asperger", "Aspergers Syndrome",
    },
    "other": {
        # 2016
        "Burn out", "Burnout", "Suicidal Ideation", "Gender Dysphoria", "Gender Identity Disorder",
        "Transgender", "Intimate Disorder", "Traumatic Brain Injury", "Sleeping Disorder",
        "Tinnitus", "We're all hurt, right?!",
        """Combination of physical impairment (strongly near-sighted) with a possibly mental one (MCD / "ADHD", though its actually a stimulus filtering impairment)""",
        # 2017-2021
        "Codependence", "Multiple Sclerosis & Mental Health", "Suicidal", "Tourette's",
    },
}


def has_condition(cell_text, group_answers):
    """1 = an answer from this group was selected, 0 = not, blank = no condition list."""
    if pd.isna(cell_text):
        return pd.NA
    chosen = {answer.strip() for answer in cell_text.split("|")}
    found = chosen & group_answers             # answers present in both sets
    return int(len(found) > 0)


def add_condition_flags(df, condition_cols):
    """One 0/1 column per (source column, condition group), named prefix + group.

    condition_cols: {source column with "A|B" text: prefix}. Safe to run twice.
    """
    new_columns = {}
    for source, prefix in condition_cols.items():
        for group, group_answers in CONDITIONS.items():
            flags = [has_condition(text, group_answers) for text in df[source]]
            new_columns[prefix + group] = pd.array(flags, dtype="Int64")   # integers that allow blanks
    new_flags = pd.DataFrame(new_columns, index=df.index)
    df = df.drop(columns=new_flags.columns, errors="ignore")
    return pd.concat([df, new_flags], axis=1)
