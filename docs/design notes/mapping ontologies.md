# Mapping between ontologies

Source: [John Beverly](https://www.youtube.com/watch?v=urj7aTBaEDM) around minute 55.

You take the source ontology and the target ontology and look at each term’s definition and label. You examine the existing axioms and see whether the definition contains some axioms that have not been formalized yet, so you can be sure that a fully axiomatized version of the source most reliably matches what the designer of the ontology had in mind.

Then, once you have that for both sides, you take the class you’re trying to map in the source with the augmented axioms and find equivalence for all of the axioms in your target ontology. You run a reasoner on the target ontology augmented with your mapped class and all your new axioms, and you see if the definition you created for your mapped class is equivalent to an existing class in the target. Then you equate them.

One idea he puts forward is to analyze the definitions using machine learning to find some common forms and grammatical structures that can directly be translated to axioms. Such a tool does not currently exist off the shelf.

If you're evaluating a mapping, you would try to do that same process for every class on both sides, and then see if a class going in one direction and then back comes back as something sensible or just as gobbledygook.