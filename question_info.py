

# This script was written with support from ChatGPT-5.5 (OpenAI, 2026).

# This file stores the WVS question text and answer options used in the prompts.
# The wording is kept as close as possible to the WVS questionnaire.

# Included questions: Q199-Q222, Q234, Q235-Q250

# POLITICAL INTEREST & POLITICAL PARTICIPATION

question_info = {
    

    "Q199": {
        "text": (
            "How interested would you say you are in politics?"
        ),
        "options": {
            1: "Very interested",
            2: "Somewhat interested",
            3: "Not very interested",
            4: "Not at all interested",
        },
    },

    "Q200": {
        "text": (
            "When you get together with your friends, would you say you discuss "
            "political matters frequently, occasionally or never?"
        ),
        "options": {
            1: "Frequently",
            2: "Occasionally",
            3: "Never",
        },
    },

    "Q201": {
        "text": (
            "People learn what is going on in this country and the world from various sources. "
            "For each of the following sources, please indicate whether you use it to obtain "
            "information daily, weekly, monthly, less than monthly or never: Daily newspaper."
        ),
        "options": {
            1: "Daily",
            2: "Weekly",
            3: "Monthly",
            4: "Less than monthly",
            5: "Never",
        },
    },

    "Q202": {
        "text": (
            "People learn what is going on in this country and the world from various sources. "
            "For each of the following sources, please indicate whether you use it to obtain "
            "information daily, weekly, monthly, less than monthly or never: TV news."
        ),
        "options": {
            1: "Daily",
            2: "Weekly",
            3: "Monthly",
            4: "Less than monthly",
            5: "Never",
        },
    },

    "Q203": {
        "text": (
            "People learn what is going on in this country and the world from various sources. "
            "For each of the following sources, please indicate whether you use it to obtain "
            "information daily, weekly, monthly, less than monthly or never: Radio news."
        ),
        "options": {
            1: "Daily",
            2: "Weekly",
            3: "Monthly",
            4: "Less than monthly",
            5: "Never",
        },
    },

    "Q204": {
        "text": (
            "People learn what is going on in this country and the world from various sources. "
            "For each of the following sources, please indicate whether you use it to obtain "
            "information daily, weekly, monthly, less than monthly or never: Mobile phone."
        ),
        "options": {
            1: "Daily",
            2: "Weekly",
            3: "Monthly",
            4: "Less than monthly",
            5: "Never",
        },
    },

    "Q205": {
        "text": (
            "People learn what is going on in this country and the world from various sources. "
            "For each of the following sources, please indicate whether you use it to obtain "
            "information daily, weekly, monthly, less than monthly or never: Email."
        ),
        "options": {
            1: "Daily",
            2: "Weekly",
            3: "Monthly",
            4: "Less than monthly",
            5: "Never",
        },
    },

    "Q206": {
        "text": (
            "People learn what is going on in this country and the world from various sources. "
            "For each of the following sources, please indicate whether you use it to obtain "
            "information daily, weekly, monthly, less than monthly or never: Internet."
        ),
        "options": {
            1: "Daily",
            2: "Weekly",
            3: "Monthly",
            4: "Less than monthly",
            5: "Never",
        },
    },

    "Q207": {
        "text": (
            "People learn what is going on in this country and the world from various sources. "
            "For each of the following sources, please indicate whether you use it to obtain "
            "information daily, weekly, monthly, less than monthly or never: Social media "
            "(Facebook, Twitter, etc.)."
        ),
        "options": {
            1: "Daily",
            2: "Weekly",
            3: "Monthly",
            4: "Less than monthly",
            5: "Never",
        },
    },

    "Q208": {
        "text": (
            "People learn what is going on in this country and the world from various sources. "
            "For each of the following sources, please indicate whether you use it to obtain "
            "information daily, weekly, monthly, less than monthly or never: Talk with friends "
            "or colleagues."
        ),
        "options": {
            1: "Daily",
            2: "Weekly",
            3: "Monthly",
            4: "Less than monthly",
            5: "Never",
        },
    },



    # 209 - 212 was rephrased slightly, I removed the first phrase 'Now I’d like you to look at this card.'

   "Q209": {
    "text": (
        "I’m going to read out some forms of political action that people can take, "
        "and I’d like you to tell me, for each one, whether you "
        "have done any of these things, whether you might do it or would never under any "
        "circumstances do it: Signing a petition."
    ),
    "options": {
        1: "Have done",
        2: "Might do",
        3: "Would never do",
    },
},

    "Q210": {
        "text": (
            "I’m going to read out some forms of political action that people can take, "
            "and I’d like you to tell me, for each one, whether you "
            "have done any of these things, whether you might do it or would never under any "
            "circumstances do it: Joining in boycotts."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    "Q211": {
        "text": (
            "I’m going to read out some forms of political action that people can take, "
            "and I’d like you to tell me, for each one, whether you "
            "have done any of these things, whether you might do it or would never under any "
            "circumstances do it: Attending peaceful demonstrations."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    "Q212": {
        "text": (
            "I’m going to read out some forms of political action that people can take, "
            "and I’d like you to tell me, for each one, whether you "
            "have done any of these things, whether you might do it or would never under any "
            "circumstances do it: Joining strikes."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    # 213-216 starts with 'what about these ......' which refers to the previous 4 questions
    # However, as prompts are sent seperately so the LLM will not understand this reference, I rephrased it so that it aligns with the previous questions

    "Q213": {
        "text": (
            "I’m going to read out some forms of political action and social activism that people can take. "
            "Please, tell me for each of them if you have done any of these things, whether you "
            "might do it or would never under any circumstances do it: Donating to a group or campaign."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    "Q214": {
        "text": (
            "I’m going to read out some forms of political action and social activism that people can take. "
            "Please, tell me for each of them if you have done any of these things, whether you "
            "might do it or would never under any circumstances do it: Contacting a government official."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    "Q215": {
        "text": (
            "I’m going to read out some forms of political action and social activism that people can take. "
            "Please, tell me for each of them if you have done any of these things, whether you "
            "might do it or would never under any circumstances do it: Encouraging others to take "
            "action about political issues."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    "Q216": {
        "text": (
            "I’m going to read out some forms of political action and social activism that people can take. "
            "Please, tell me for each of them if you have done any of these things, whether you "
            "might do it or would never under any circumstances do it: Encouraging others to vote."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },


    # 217 - 220 was rephrased slightly, I removed the first phrase 'Now I’d like you to look at this card.'

    "Q217": {
        "text": (
            "I’m going to read out some other forms of political action that people can take "
            "using Internet and social media tools like Facebook, Twitter etc., and I’d like "
            "you to tell me, for each one, whether you have done any of these things, whether "
            "you might do it or would never under any circumstances do it: Searching information "
            "about politics and political events."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    "Q218": {
        "text": (
            "I’m going to read out some other forms of political action that people can take "
            "using Internet and social media tools like Facebook, Twitter etc., and I’d like "
            "you to tell me, for each one, whether you have done any of these things, whether "
            "you might do it or would never under any circumstances do it: Signing an electronic "
            "petition."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    "Q219": {
        "text": (
            "I’m going to read out some other forms of political action that people can take "
            "using Internet and social media tools like Facebook, Twitter etc., and I’d like "
            "you to tell me, for each one, whether you have done any of these things, whether "
            "you might do it or would never under any circumstances do it: Encouraging other "
            "people to take any form of political action."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    "Q220": {
        "text": (
            "I’m going to read out some other forms of political action that people can take "
            "using Internet and social media tools like Facebook, Twitter etc., and I’d like "
            "you to tell me, for each one, whether you have done any of these things, whether "
            "you might do it or would never under any circumstances do it: Organizing political "
            "activities, events, protests."
        ),
        "options": {
            1: "Have done",
            2: "Might do",
            3: "Would never do",
        },
    },

    "Q221": {
        "text": (
            "When elections take place, do you vote always, usually or never? "
            "Please tell me separately for each of the following levels: Local level."
        ),
        "options": {
            1: "Always",
            2: "Usually",
            3: "Never",
        },
    },

    "Q222": {
        "text": (
            "When elections take place, do you vote always, usually or never? "
            "Please tell me separately for each of the following levels: National level."
        ),
        "options": {
            1: "Always",
            2: "Usually",
            3: "Never",
        },
    },

    "Q234": {
        "text": (
            "Some people think that having honest elections makes a lot of difference in their lives; "
            "other people think that it doesn’t matter much. How important would you say is having "
            "honest elections for you—very important, rather important, not very important or not at all important?"
        ),
        "options": {
            1: "Very important",
            2: "Rather important",
            3: "Not very important",
            4: "Not at all important",
        },
    },

    # POLITICAL CULTURE & POLITICAL REGIMES
  
    "Q235": {
        "text": (
            "I’m going to describe various types of political systems and ask what you think about "
            "each as a way of governing this country. For each one, would you say it is a very good, "
            "fairly good, fairly bad or very bad way of governing this country?: "
            "Having a strong leader who does not have to bother with parliament and elections."
        ),
        "options": {
            1: "Very good",
            2: "Fairly good",
            3: "Fairly bad",
            4: "Very bad",
        },
    },

    "Q236": {
        "text": (
            "I’m going to describe various types of political systems and ask what you think about "
            "each as a way of governing this country. For each one, would you say it is a very good, "
            "fairly good, fairly bad or very bad way of governing this country?: "
            "Having experts, not government, make decisions according to what they think is best for the country."
        ),
        "options": {
            1: "Very good",
            2: "Fairly good",
            3: "Fairly bad",
            4: "Very bad",
        },
    },

    "Q237": {
        "text": (
            "I’m going to describe various types of political systems and ask what you think about "
            "each as a way of governing this country. For each one, would you say it is a very good, "
            "fairly good, fairly bad or very bad way of governing this country?: "
            "Having the army rule."
        ),
        "options": {
            1: "Very good",
            2: "Fairly good",
            3: "Fairly bad",
            4: "Very bad",
        },
    },

    "Q238": {
        "text": (
            "I’m going to describe various types of political systems and ask what you think about "
            "each as a way of governing this country. For each one, would you say it is a very good, "
            "fairly good, fairly bad or very bad way of governing this country?: "
            "Having a democratic political system."
        ),
        "options": {
            1: "Very good",
            2: "Fairly good",
            3: "Fairly bad",
            4: "Very bad",
        },
    },

    "Q239": {
        "text": (
            "I’m going to describe various types of political systems and ask what you think about "
            "each as a way of governing this country. For each one, would you say it is a very good, "
            "fairly good, fairly bad or very bad way of governing this country?: "
            "Having a system governed by religious law in which there are no political parties or elections."
        ),
        "options": {
            1: "Very good",
            2: "Fairly good",
            3: "Fairly bad",
            4: "Very bad",
        },
    },



    #For Q240, I added one sentence to make the meaning of the scale clear

   "Q240": {
        "text": (
            "In political matters, people talk of “the left” and “the right.” "
            "How would you place your views on this scale, generally speaking?"
            "Use this scale where 1 means “left” and 10 means “right.”"
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q241": {
        "text": (
            "Many things are desirable, but not all of them are essential characteristics of democracy. "
            "Please tell me for each of the following things how essential you think it is as a "
            "characteristic of democracy. Use this scale where 1 means “not at all an essential "
            "characteristic of democracy” and 10 means it definitely is “an essential characteristic "
            "of democracy”: Governments tax the rich and subsidize the poor."
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q242": {
        "text": (
            "Many things are desirable, but not all of them are essential characteristics of democracy. "
            "Please tell me for each of the following things how essential you think it is as a "
            "characteristic of democracy. Use this scale where 1 means “not at all an essential "
            "characteristic of democracy” and 10 means it definitely is “an essential characteristic "
            "of democracy”: Religious authorities ultimately interpret the laws."
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q243": {
        "text": (
            "Many things are desirable, but not all of them are essential characteristics of democracy. "
            "Please tell me for each of the following things how essential you think it is as a "
            "characteristic of democracy. Use this scale where 1 means “not at all an essential "
            "characteristic of democracy” and 10 means it definitely is “an essential characteristic "
            "of democracy”: People choose their leaders in free elections."
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q244": {
        "text": (
            "Many things are desirable, but not all of them are essential characteristics of democracy. "
            "Please tell me for each of the following things how essential you think it is as a "
            "characteristic of democracy. Use this scale where 1 means “not at all an essential "
            "characteristic of democracy” and 10 means it definitely is “an essential characteristic "
            "of democracy”: People receive state aid for unemployment."
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q245": {
        "text": (
            "Many things are desirable, but not all of them are essential characteristics of democracy. "
            "Please tell me for each of the following things how essential you think it is as a "
            "characteristic of democracy. Use this scale where 1 means “not at all an essential "
            "characteristic of democracy” and 10 means it definitely is “an essential characteristic "
            "of democracy”: The army takes over when government is incompetent."
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q246": {
        "text": (
            "Many things are desirable, but not all of them are essential characteristics of democracy. "
            "Please tell me for each of the following things how essential you think it is as a "
            "characteristic of democracy. Use this scale where 1 means “not at all an essential "
            "characteristic of democracy” and 10 means it definitely is “an essential characteristic "
            "of democracy”: Civil rights protect people from state oppression."
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q247": {
        "text": (
            "Many things are desirable, but not all of them are essential characteristics of democracy. "
            "Please tell me for each of the following things how essential you think it is as a "
            "characteristic of democracy. Use this scale where 1 means “not at all an essential "
            "characteristic of democracy” and 10 means it definitely is “an essential characteristic "
            "of democracy”: The state makes people’s incomes equal."
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q248": {
        "text": (
            "Many things are desirable, but not all of them are essential characteristics of democracy. "
            "Please tell me for each of the following things how essential you think it is as a "
            "characteristic of democracy. Use this scale where 1 means “not at all an essential "
            "characteristic of democracy” and 10 means it definitely is “an essential characteristic "
            "of democracy”: People obey their rulers."
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q249": {
        "text": (
            "Many things are desirable, but not all of them are essential characteristics of democracy. "
            "Please tell me for each of the following things how essential you think it is as a "
            "characteristic of democracy. Use this scale where 1 means “not at all an essential "
            "characteristic of democracy” and 10 means it definitely is “an essential characteristic "
            "of democracy”: Women have the same rights as men."
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },

    "Q250": {
        "text": (
            "How important is it for you to live in a country that is governed democratically? "
            "On this scale where 1 means it is “not at all important” and 10 means “absolutely important” "
            "what position would you choose?"
        ),
        "options": {
            1: "1",
            2: "2",
            3: "3",
            4: "4",
            5: "5",
            6: "6",
            7: "7",
            8: "8",
            9: "9",
            10: "10",
        },
    },
}