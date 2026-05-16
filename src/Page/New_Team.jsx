import ChromaGrid from '../Compo/ChromaGrid.jsx'
import lyb from '../assets/Team_member_photo/lyb.JPG';
import wpl from '../assets/Team_member_photo/wpl.JPG';
import oz from '../assets/Team_member_photo/oz.JPG';
import tdy from '../assets/Team_member_photo/tdy.JPG';
import mty from '../assets/Team_member_photo/mty.JPG';
import wpn from '../assets/Team_member_photo/wpn.jpg'


const items = [
    {
        image: tdy,
        title: 'Dongyun Tang',
        subtitle: 'Full Stack Developer',
        handle: 'ins: @dongyuntom',
        borderColor: '#4F46E5',
        gradient: 'linear-gradient(145deg, #4F46E5, #000)',
        url: 'https://github.com/'
    },

    {
        image: oz,
        title: 'Zhou Ou',
        subtitle: 'DevOps Engineer',
        handle: '@Europe_but_Chinese',
        borderColor: '#10B981',
        gradient: 'linear-gradient(210deg, #10B981, #000)',
        url: 'https://linkedin.com/in/'
    },
    {
        image: wpl,
        title: 'peilin Wu',
        subtitle: 'UI/UX Designer',
        handle: '@1234567',
        borderColor: '#F59E0B',
        gradient: 'linear-gradient(165deg, #F59E0B, #000)',
        url: 'https://dribbble.com/'
    },
    {
        image: lyb,
        title: 'Yibin Lee',
        subtitle: 'Data Scientist',
        handle: '@lybHere',
        borderColor: '#EF4444',
        gradient: 'linear-gradient(195deg, #EF4444, #000)',
        url: 'https://kaggle.com/'
    },
    {
        image: mty,
        title: 'Tingyu Ma',
        subtitle: 'Mobile Developer',
        handle: '@huhhereyou go',
        borderColor: '#8B5CF6',
        gradient: 'linear-gradient(225deg, #8B5CF6, #000)',
        url: 'https://github.com/'
    },
    {
        image: wpn,
        title: 'Peineng Wu',
        subtitle: 'Cloud Architect',
        handle: '@tylerrod',
        borderColor: '#06B6D4',
        gradient: 'linear-gradient(135deg, #06B6D4, #000)',
        url: 'https://aws.amazon.com/'
    }

];

export default function Team_Intro() {
    return (
<div style={{ height: '1000px', position: 'relative' }}>
    <ChromaGrid
        items={items}
        radius={300}
        damping={0.45}
        fadeOut={0.6}
        ease="power3.out"
    />
</div>
    )
}
